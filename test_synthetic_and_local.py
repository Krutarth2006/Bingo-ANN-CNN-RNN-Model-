import os
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.pipeline import VisualPulsePipeline
from train_models import SyntheticObjectDataset
from models.cnn_detector import CORE_CATEGORIES

def test_pipeline_on_dataset():
    print("=========================================================")
    print("   VisualPulse AI - Dataset & Pipeline Verification      ")
    print("=========================================================")
    
    pipeline = VisualPulsePipeline(catalog_path="data/catalog.json", model_weights_path="models/cnn_weights.pth")
    dataset = SyntheticObjectDataset(CORE_CATEGORIES, samples_per_category=2)
    
    correct_detections = 0
    total_tests = len(dataset)
    
    print(f"\n[*] Evaluating pipeline on {total_tests} category images...")
    
    for i in range(total_tests):
        raw_img, expected_label_idx = dataset[i]
        expected_cat = CORE_CATEGORIES[expected_label_idx]
        
        result = pipeline.process_image(raw_img, top_k_recommendations=4)
        detected_cat = result["cnn_stage"]["detected_category"]
        conf = result["cnn_stage"]["confidence_score"]
        recs = result["ann_stage"]["products"]
        
        is_match = (detected_cat == expected_cat)
        if is_match:
            correct_detections += 1
            status = "MATCH [PASS]"
        else:
            status = "MISMATCH [FAIL]"
            
        print(f"Sample #{i+1:02d} | Expected: '{expected_cat}' | Detected: '{detected_cat}' ({conf}%) | {status}")
        print(f"   -> Top Suggestion: {recs[0]['title']} [{recs[0]['match_score']}% Match]")
        
        assert len(recs) > 0, "Recommendations must not be empty"
        assert recs[0]["is_direct_match"] or len(result["ann_stage"]["direct_matches"]) > 0, "Direct category match expected in recommendations"
        
    accuracy = (correct_detections / total_tests) * 100
    print("\n=========================================================")
    print(f"   Dataset Test Accuracy: {accuracy:.2f}% ({correct_detections}/{total_tests})")
    print("=========================================================")
    assert accuracy >= 90.0, f"Expected accuracy >= 90%, got {accuracy}%"

if __name__ == "__main__":
    test_pipeline_on_dataset()
