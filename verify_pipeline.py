import os
import sys
from PIL import Image

# Add current dir to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.pipeline import VisualPulsePipeline

def test_pipeline():
    print("==========================================")
    print("   VisualPulse AI Pipeline Test Suite     ")
    print("==========================================")
    
    # 1. Initialize Pipeline
    pipeline = VisualPulsePipeline(catalog_path="data/catalog.json", model_weights_path="models/cnn_weights.pth")
    
    # 2. Create synthetic test image (Red Sports Car aesthetic)
    test_img = Image.new('RGB', (224, 224), color=(220, 20, 60))
    
    # 3. Process through pipeline
    print("\n[*] Processing test image through CNN -> RNN -> ANN pipeline...")
    result = pipeline.process_image(test_img, top_k_recommendations=4)
    
    print("\n[+] SUCCESS! Pipeline Execution Results:")
    print(f"    - Execution Timings: {result['pipeline_timing']}")
    print(f"    - CNN Detected Category: {result['cnn_stage']['detected_category']} (Confidence: {result['cnn_stage']['confidence_score']}%)")
    print(f"    - RNN Summary: {result['rnn_stage']['summary']}")
    print(f"    - RNN Generated Narrative: {result['rnn_stage']['full_description']}")
    print(f"    - ANN Product Recommendations ({result['ann_stage']['total_recommended']} items):")
    for prod in result['ann_stage']['products']:
        print(f"        * [{prod['match_score']}% Match] {prod['title']} ({prod['price']} @ {prod['platform']})")
        
    assert result["status"] == "success", "Pipeline status must be success"
    assert len(result["ann_stage"]["products"]) > 0, "Recommendations must not be empty"
    print("\n[+] All verification assertions PASSED successfully!")

if __name__ == "__main__":
    test_pipeline()
