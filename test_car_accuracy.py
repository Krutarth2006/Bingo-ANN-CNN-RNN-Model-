import urllib.request
import io
from PIL import Image
from models.cnn_detector import CNNFeatureExtractor

def test_car():
    cnn = CNNFeatureExtractor()
    url = "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=800&auto=format&fit=crop&q=80"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as resp:
        img = Image.open(io.BytesIO(resp.read()))
        
    pred_idx, conf, emb = cnn.extract_from_image(img)
    cat_name = cnn.categories[pred_idx]
    print(f"Test Result: Category = '{cat_name}', Confidence = {conf*100:.2f}%")
    assert cat_name == "Sports Car", f"Expected Sports Car, got {cat_name}"
    print("[+] Sports Car detection test PASSED!")

if __name__ == "__main__":
    test_car()
