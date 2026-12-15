import urllib.request
from io import BytesIO
from PIL import Image
from models.pipeline import VisualPulsePipeline

pipeline = VisualPulsePipeline(catalog_path="data/catalog.json")

url = "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=800&auto=format&fit=crop&q=80"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req) as resp:
    img = Image.open(BytesIO(resp.read())).convert('RGB')

res = pipeline.process_image(img)
print("==========================================")
print("Detected Category:", res['cnn_stage']['detected_category'])
print("Confidence:", res['cnn_stage']['confidence_score'], "%")
print("Top 3 Candidates:", res['cnn_stage']['top_candidates'])
print("==========================================")
