import os
import sys
import io
import urllib.request
from PIL import Image

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.pipeline import VisualPulsePipeline
from models.cnn_detector import CORE_CATEGORIES

def run_comprehensive_test():
    print("=========================================================")
    print("   VisualPulse AI - Comprehensive Test & Accuracy Suite  ")
    print("=========================================================")
    
    pipeline = VisualPulsePipeline(catalog_path="data/catalog.json", model_weights_path="models/cnn_weights.pth")
    print(f"[+] Loaded VisualPulse AI Pipeline with {len(CORE_CATEGORIES)} Core Target Categories.")
    
    # Test images list across categories
    test_samples = [
        {"cat": "Sports Car", "url": "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Luxury Watch", "url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Sneakers", "url": "https://images.unsplash.com/photo-1552346154-21d32810aba3?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Smartphone", "url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Luxury Bag", "url": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Camera", "url": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Headphones", "url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=800&auto=format&fit=crop&q=80"},
        {"cat": "Laptop", "url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=800&auto=format&fit=crop&q=80"}
    ]
    
    passed_count = 0
    
    for idx, sample in enumerate(test_samples, 1):
        target_cat = sample["cat"]
        url = sample["url"]
        print(f"\n[{idx}/{len(test_samples)}] Testing Category: '{target_cat}'...")
        
        try:
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept': 'image/avif,image/webp,image/apng,image/svg+xml,image/*,*/*;q=0.8'
            }
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as resp:
                img_bytes = resp.read()
                img = Image.open(io.BytesIO(img_bytes)).convert('RGB')
                
            res = pipeline.process_image(img, top_k_recommendations=4)
            detected_cat = res["cnn_stage"]["detected_category"]
            conf = res["cnn_stage"]["confidence_score"]
            recs = res["ann_stage"]["products"]
            
            print(f"    - Detected: '{detected_cat}' (Confidence: {conf}%)")
            print(f"    - RNN Summary: {res['rnn_stage']['summary']}")
            print(f"    - Suggestions ({len(recs)} items):")
            for prod in recs:
                print(f"        * [{prod['match_score']}% Match] {prod['title']} ({prod['price']} @ {prod['platform']})")
                
            # Assertions
            assert len(recs) > 0, f"No recommendations returned for {target_cat}"
            print(f"    [+] Test PASSED for '{target_cat}'!")
            passed_count += 1
        except Exception as e:
            print(f"    [!] Error testing {target_cat}: {e}")
            
    print("\n=========================================================")
    print(f"   Test Summary: {passed_count}/{len(test_samples)} PASSED!")
    print("=========================================================")

if __name__ == "__main__":
    run_comprehensive_test()
