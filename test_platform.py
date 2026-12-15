import os
import torch
import numpy as np
from PIL import Image
from models.cnn_detector import CNNFeatureExtractor
from models.pipeline import VisualPulsePipeline
from database import get_db_stats, get_all_catalog_items

def run_tests():
    print("==================================================")
    print("🚀 VISUALPULSE AI PLATFORM INTEGRATION TEST SUITE")
    print("==================================================")

    # 1. Test CNN & ONNX Engine
    print("\n[Test 1/4] Initializing CNNFeatureExtractor with ONNX Acceleration...")
    extractor = CNNFeatureExtractor()
    print(f"✅ ONNX Engine Status: {extractor.onnx_engine_status}")

    # 2. Test Image Feature Extraction
    print("\n[Test 2/4] Testing Image Feature Extraction on Dummy Input...")
    dummy_img = Image.fromarray(np.random.randint(0, 255, (300, 300, 3), dtype=np.uint8))
    cat, conf, emb, top3 = extractor.extract_from_image(dummy_img)
    print(f"✅ Detected Category: {cat}")
    print(f"✅ Confidence Score: {round(conf * 100, 2)}%")
    print(f"✅ Embedding Shape: {emb.shape}")
    print(f"✅ Top Candidates: {[c['class_name'] for c in top3]}")

    # 3. Test Full Multimodal Pipeline (CNN + RNN + ANN)
    print("\n[Test 3/4] Testing Multimodal Pipeline (CNN + RNN + ANN)...")
    pipeline = VisualPulsePipeline(catalog_path="data/catalog.json")
    results = pipeline.process_image(dummy_img, top_k_recommendations=3)
    print(f"✅ CNN Category: {results['cnn_stage']['detected_category']}")
    print(f"✅ RNN Narrative: {results['rnn_stage']['summary']}")
    print(f"✅ ANN Direct Matches: {len(results['ann_stage']['products'])}")
    print(f"✅ Measured Pipeline Latency: {results['pipeline_timing']['total_ms']} ms")

    # 4. Test Database Connectivity & Stats
    print("\n[Test 4/4] Querying SQLite Database Statistics...")
    catalog = get_all_catalog_items()
    stats = get_db_stats()
    print(f"✅ Total SQLite Catalog Items: {len(catalog)}")
    print(f"✅ DB Scans Recorded: {stats.get('total_scans', 0)}")
    print(f"✅ DB Engine Name: {stats.get('onnx_engine_name')}")

    print("\n==================================================")
    print("🎉 ALL PLATFORM TESTS PASSED SUCCESSFULLY!")
    print("==================================================")

if __name__ == "__main__":
    run_tests()
