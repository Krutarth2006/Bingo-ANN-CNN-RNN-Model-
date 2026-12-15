import os
import time
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from PIL import Image, ImageDraw

from models.cnn_detector import CNNFeatureExtractor, CORE_CATEGORIES

class SyntheticObjectDataset(Dataset):
    """
    Automated Dataset Generator for training and fine-tuning CNN object classifier
    and 128D visual embedding projection layers across all 10 core object categories.
    Generates synthetic visual patterns with geometric shapes and color transformations.
    """
    def __init__(self, categories, samples_per_category=50, transform=None):
        self.categories = categories
        self.transform = transform
        self.data = []
        self.labels = []
        
        # Color palettes per category (matching design specs)
        color_maps = {
            "Sports Car": [(220, 20, 60), (255, 215, 0), (20, 20, 20)],
            "Luxury Watch": [(192, 192, 192), (218, 165, 32), (0, 51, 102)],
            "Sneakers": [(255, 69, 0), (50, 205, 50), (245, 245, 245)],
            "Smartphone": [(112, 128, 144), (25, 25, 112), (220, 220, 220)],
            "Luxury Bag": [(139, 69, 19), (210, 105, 30), (255, 228, 196)],
            "Camera": [(30, 30, 30), (70, 130, 180), (105, 105, 105)],
            "Headphones": [(75, 0, 130), (0, 128, 128), (47, 79, 79)],
            "Ergonomic Chair": [(40, 40, 40), (100, 149, 237), (169, 169, 169)],
            "Laptop": [(192, 192, 192), (119, 136, 153), (15, 15, 15)],
            "Sunglasses": [(218, 165, 32), (0, 0, 0), (178, 34, 34)]
        }
        
        print(f"[Dataset] Generating {samples_per_category * len(categories)} synthetic samples for {len(categories)} categories...")
        for cat_idx, category in enumerate(categories):
            colors = color_maps.get(category, [(100, 100, 100), (200, 200, 200), (50, 50, 50)])
            for i in range(samples_per_category):
                img = Image.new('RGB', (224, 224), color=(240, 242, 245))
                draw = ImageDraw.Draw(img)
                
                c1 = colors[i % len(colors)]
                c2 = colors[(i + 1) % len(colors)]
                c3 = colors[(i + 2) % len(colors)]
                
                offset = (i * 4) % 15
                
                if category == "Sports Car":
                    draw.rectangle([30 + offset, 90, 190 - offset, 145], fill=c1, outline=c2, width=4)
                    draw.polygon([(60 + offset, 90), (90, 55), (140, 55), (160 - offset, 90)], fill=c2)
                    draw.ellipse([50 + offset, 130, 80 + offset, 160], fill=c3)
                    draw.ellipse([140 - offset, 130, 170 - offset, 160], fill=c3)
                    
                elif category == "Luxury Watch":
                    draw.ellipse([45 + offset, 45 + offset, 179 - offset, 179 - offset], fill=c1, outline=c2, width=6)
                    draw.ellipse([75 + offset, 75 + offset, 149 - offset, 149 - offset], fill=c2)
                    draw.line([112, 112, 112, 70], fill=(255, 255, 255), width=3)
                    draw.line([112, 112, 140, 112], fill=(255, 255, 255), width=3)
                    
                elif category == "Sneakers":
                    draw.rounded_rectangle([30 + offset, 100, 190 - offset, 160], radius=15, fill=c1, outline=c2, width=4)
                    draw.polygon([(30 + offset, 100), (80 + offset, 50), (120, 100)], fill=c2)
                    draw.rectangle([25 + offset, 150, 195 - offset, 170], fill=c3)
                    
                elif category == "Smartphone":
                    draw.rounded_rectangle([65 + offset, 20, 159 - offset, 204], radius=18, fill=c1, outline=c2, width=5)
                    draw.rounded_rectangle([72 + offset, 32, 152 - offset, 192], radius=10, fill=c2)
                    draw.ellipse([105, 24, 119, 28], fill=c3)
                    
                elif category == "Luxury Bag":
                    draw.rounded_rectangle([40 + offset, 80, 184 - offset, 184], radius=12, fill=c1, outline=c2, width=5)
                    draw.arc([70 + offset, 40, 154 - offset, 100], start=180, end=0, fill=c2, width=6)
                    draw.rectangle([100, 110, 124, 134], fill=c3)
                    
                elif category == "Camera":
                    draw.rounded_rectangle([35 + offset, 70, 189 - offset, 170], radius=10, fill=c1, outline=c2, width=5)
                    draw.rectangle([80, 45, 144, 70], fill=c2)
                    draw.ellipse([70 + offset, 80, 154 - offset, 160], fill=c2, outline=c3, width=6)
                    
                elif category == "Headphones":
                    draw.arc([40 + offset, 30, 184 - offset, 160], start=180, end=0, fill=c1, width=8)
                    draw.ellipse([30 + offset, 110, 75 + offset, 175], fill=c2, outline=c3, width=4)
                    draw.ellipse([149 - offset, 110, 194 - offset, 175], fill=c2, outline=c3, width=4)
                    
                elif category == "Ergonomic Chair":
                    draw.rounded_rectangle([60 + offset, 30, 164 - offset, 120], radius=15, fill=c1, outline=c2, width=5)
                    draw.rounded_rectangle([50 + offset, 125, 174 - offset, 150], radius=8, fill=c2)
                    draw.line([112, 150, 112, 190], fill=c3, width=6)
                    draw.line([70, 190, 154, 190], fill=c3, width=6)
                    
                elif category == "Laptop":
                    draw.rounded_rectangle([50 + offset, 40, 174 - offset, 140], radius=8, fill=c1, outline=c2, width=4)
                    draw.rectangle([60 + offset, 50, 164 - offset, 130], fill=c2)
                    draw.polygon([(30 + offset, 145), (194 - offset, 145), (204 - offset, 165), (20 + offset, 165)], fill=c3)
                    
                elif category == "Sunglasses":
                    draw.ellipse([30 + offset, 80, 100 + offset, 140], fill=c1, outline=c2, width=5)
                    draw.ellipse([120 - offset, 80, 190 - offset, 140], fill=c1, outline=c2, width=5)
                    draw.line([100 + offset, 95, 120 - offset, 95], fill=c2, width=5)
                    draw.line([30 + offset, 95, 15, 80], fill=c3, width=4)
                    draw.line([190 - offset, 95, 205, 80], fill=c3, width=4)
                    
                self.data.append(img)
                self.labels.append(cat_idx)
                
    def __len__(self) -> int:
        return len(self.data)
        
    def __getitem__(self, idx: int):
        img = self.data[idx]
        label = self.labels[idx]
        if self.transform:
            img = self.transform(img)
        return img, label

def train_cnn_model(epochs: int = 8, batch_size: int = 16, lr: float = 0.001):
    categories = CORE_CATEGORIES
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("==========================================")
    print("   VisualPulse AI Model Training Suite   ")
    print("==========================================")
    print(f"[*] Target Device: {device}")
    
    # Initialize CNN model
    model = CNNFeatureExtractor(num_classes=len(categories), feature_dim=128).to(device)
    
    # Build Datasets
    train_dataset = SyntheticObjectDataset(categories, samples_per_category=45, transform=model.transform)
    val_dataset = SyntheticObjectDataset(categories, samples_per_category=15, transform=model.transform)
    
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_dataset, batch_size=batch_size, shuffle=False)
    
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=lr, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=epochs)
    
    start_time = time.time()
    best_acc = 0.0
    
    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for images, labels in train_loader:
            images, labels = images.to(device), labels.to(device)
            
            optimizer.zero_grad()
            custom_logits, _, _ = model(images)
            loss = criterion(custom_logits, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item() * images.size(0)
            _, preds = torch.max(custom_logits, 1)
            correct += torch.sum(preds == labels).item()
            total += labels.size(0)
            
        scheduler.step()
        epoch_loss = running_loss / total
        epoch_acc = (correct / total) * 100
        
        # Validation pass
        model.eval()
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(device), labels.to(device)
                custom_logits, _, _ = model(images)
                _, preds = torch.max(custom_logits, 1)
                val_correct += torch.sum(preds == labels).item()
                val_total += labels.size(0)
                
        val_acc = (val_correct / val_total) * 100
        print(f"Epoch {epoch}/{epochs} | Train Loss: {epoch_loss:.4f} | Train Acc: {epoch_acc:.1f}% | Val Acc: {val_acc:.1f}%")
        
        if val_acc >= best_acc:
            best_acc = val_acc
            os.makedirs("models", exist_ok=True)
            torch.save(model.state_dict(), "models/cnn_weights.pth")
            
    total_time = time.time() - start_time
    print(f"\n[+] CNN Model Training Complete in {total_time:.2f}s!")
    print(f"[+] Best Validation Accuracy: {best_acc:.2f}%")
    print(" Saved weights to: models/cnn_weights.pth")

if __name__ == "__main__":
    train_cnn_model(epochs=8, batch_size=16)
