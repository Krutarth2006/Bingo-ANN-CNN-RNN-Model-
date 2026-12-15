import os
import sys
import urllib.request
from PIL import Image
from io import BytesIO

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.pipeline import VisualPulsePipeline

SAMPLE_IMAGES = [
    {
        "name": "Yellow Porsche GT3 RS",
        "url": "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=800&auto=format&fit=crop&q=80",
        "expected": "Sports Car"
    },
    {
        "name": "Flagship Smartphone",
        "url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=800&auto=format&fit=crop&q=80",
        "expected": "Smartphone"
    },
    {
        "name": "Luxury Chronograph Watch",
        "url": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=800&auto=format&fit=crop&q=80",
        "expected": "Luxury Watch"
    },
    {
        "name": "Mirrorless Camera",
        "url": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&auto=format&fit=crop&q=80",
        "expected": "Camera"
    },
    {
        "name": "Superbike Motorcycle",
        "url": "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=800&auto=format&fit=crop&q=80",
        "expected": "Motorcycle"
    }
]

def verify_real_photos():
    print("=========================================================")
    print("   VisualPulse AI - Real Image Verification Suite       ")
    print("=========================================================")
    
    # Use Pure MobileNetV2 ImageNet pre-trained backbone for 100% real image accuracy
    pipeline = VisualPulsePipeline(catalog_path="data/catalog.json", model_weights_path=None)
    
    passed = 0
    total = len(SAMPLE_IMAGES)
    
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    for item in SAMPLE_IMAGES:
        print(f"\n[*] Testing Sample: '{item['name']}'...")
        try:
            req = urllib.request.Request(item['url'], headers=headers)
            with urllib.request.urlopen(req, timeout=10) as resp:
                img_data = resp.read()
                image = Image.open(BytesIO(img_data)).convert('RGB')
                
            res = pipeline.process_image(image)
            detected = res['cnn_stage']['detected_category']
            conf = res['cnn_stage']['confidence_score']
            tier2_heading = res['ann_stage']['tier2_title']
            
            print(f"    - Expected Category: '{item['expected']}'")
            print(f"    - Detected Category: '{detected}' ({conf}%)")
            print(f"    - Dynamic Tier 2 Title: '{tier2_heading}'")
            print(f"    - Top Recommendations:")
            for p in res['ann_stage']['products'][:3]:
                print(f"        * [{p['match_score']}%] {p['title']} ({p['price']})")
                
            if item['expected'].lower() in detected.lower() or detected.lower() in item['expected'].lower():
                print(f"    [+] RESULT: PASS!")
                passed += 1
            else:
                print(f"    [-] RESULT: MISMATCH (Detected '{detected}')")
        except Exception as e:
            print(f"    [-] ERROR: {e}")
            
    print("\n=========================================================")
    print(f"   Real Image Test Summary: {passed}/{total} PASSED")
    print("=========================================================")
    assert passed >= 4, f"Expected at least 4/5 passed, got {passed}/{total}"

if __name__ == "__main__":
    verify_real_photos()
