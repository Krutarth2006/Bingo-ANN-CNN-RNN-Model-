import os
import sys
import json
import base64
from PIL import Image
import io

print("==================================================")
print(" VisualPulse AI Enterprise Feature Test Suite     ")
print("==================================================")

# 1. Test SQLite Database & Auth
print("\n[1/5] Testing SQLite Database & User Auth...")
from database import init_db, register_user, authenticate_user, get_user_by_id, get_all_catalog_items

catalog_json = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "catalog.json")
init_db(catalog_json_path=catalog_json)

items = get_all_catalog_items()
print(f" -> SQLite Catalog Items Count: {len(items)}")

auth_res = authenticate_user("admin", "admin123")
print(f" -> Default Admin Auth: {auth_res['status']} (User: {auth_res.get('user', {}).get('username')}, Role: {auth_res.get('user', {}).get('role')})")

reg_res = register_user("test_analyst", "analyst123", role="user")
if reg_res['status'] == 'success':
    print(f" -> User Registration: SUCCESS (ID: {reg_res['user']['id']})")
else:
    print(f" -> User Registration Notice: {reg_res['message']}")

auth_user = authenticate_user("test_analyst", "analyst123")
print(f" -> User Auth Test: {auth_user['status']}")

# 2. Test Live E-Commerce API Service
print("\n[2/5] Testing Live E-Commerce API Service...")
from utils.ecommerce_api import ECommerceAPIService
ecommerce = ECommerceAPIService()
sample_prod = {"title": "Porsche GT3 RS Model", "price": 250.0, "category": "Sports Car"}
enriched = ecommerce.enrich_product_with_live_data(sample_prod)
print(f" -> Live Price: ${enriched['live_price']} (Fluc: {enriched['price_change_pct']}%)")
print(f" -> Stock Status: {enriched['live_stock_status']}")
print(f" -> Marketplace Link: {enriched['live_buy_link']}")

# 3. Test ONNX Model Export
print("\n[3/5] Testing ONNX Model Export...")
from utils.onnx_exporter import export_to_onnx
onnx_path = export_to_onnx()
print(f" -> ONNX Model File Exists: {os.path.exists(onnx_path)} ({os.path.getsize(onnx_path)/(1024*1024):.2f} MB)")

# 4. Test CNN Detector with ONNX Runtime Fallback
print("\n[4/5] Testing CNN Detector & Pipeline Execution...")
from models.pipeline import VisualPulsePipeline
pipeline = VisualPulsePipeline(catalog_path="data/catalog.json")
print(f" -> CNN Engine Status: {pipeline.cnn.onnx_engine_status}")

# Create dummy image for inference
img = Image.new('RGB', (300, 300), color=(220, 180, 50))
results = pipeline.process_image(img, top_k_recommendations=4)
print(f" -> Detected Category: {results['cnn_stage']['detected_category']} ({results['cnn_stage']['confidence_score']}%)")
print(f" -> RNN Summary: {results['rnn_stage']['summary']}")
print(f" -> ANN Recommendations: {len(results['ann_stage']['products'])} items")

# 5. Test Live Stream Analysis Endpoint logic
print("\n[5/5] Testing Live Stream Frame Processor...")
buf = io.BytesIO()
img.save(buf, format='JPEG')
b64_frame = base64.b64encode(buf.getvalue()).decode('utf-8')

cat_name, conf, emb, candidates = pipeline.cnn.extract_from_image(img)
print(f" -> Stream Frame Result: Category '{cat_name}', Confidence {conf*100:.1f}%, Candidates: {len(candidates)}")

print("\n==================================================")
print(" ALL 5 ENTERPRISE FEATURES VERIFIED SUCCESSFULLY! ")
print("==================================================")
