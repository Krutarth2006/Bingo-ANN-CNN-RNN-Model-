import json
import numpy as np

def generate_embedding(seed, cat_offset=0.0):
    np.random.seed(seed)
    base = np.random.randn(128)
    base[0] += cat_offset
    norm = np.linalg.norm(base)
    return (base / norm).tolist()

catalog = [
    # 1. SPORTS CAR
    {
        "id": "prod_car_01",
        "title": "Porsche 911 GT3 RS Coupe - Racing Yellow",
        "category": "Sports Car",
        "related_categories": ["Racing Gear", "Action Camera", "Luxury Watch"],
        "brand": "Porsche",
        "price": "$241,300",
        "platform": "Porsche Official / Dupont Registry",
        "store_url": "https://www.google.com/search?q=porsche+911+gt3+rs&tbm=shop",
        "rating": 4.98,
        "reviews_count": 510,
        "image_url": "https://images.unsplash.com/photo-1614162692292-7ac56d7f7f1e?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(101, 2.5)
    },
    {
        "id": "prod_car_02",
        "title": "Ferrari F8 Tributo V8 Twin-Turbo Coupe",
        "category": "Sports Car",
        "related_categories": ["Racing Gear", "Luxury Watch"],
        "brand": "Ferrari",
        "price": "$280,000",
        "platform": "Ferrari Official / DuPont Registry",
        "store_url": "https://www.google.com/search?q=ferrari+f8+tributo&tbm=shop",
        "rating": 4.95,
        "reviews_count": 340,
        "image_url": "https://images.unsplash.com/photo-1583121274602-3e2820c69888?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(102, 2.5)
    },
    {
        "id": "prod_car_acc_01",
        "title": "Sparco Pro-Racer Carbon Driving Gloves",
        "category": "Racing Gear",
        "related_categories": ["Sports Car", "Sunglasses"],
        "brand": "Sparco",
        "price": "$189",
        "platform": "Sparco Official / Amazon",
        "store_url": "https://www.google.com/search?q=sparco+driving+gloves&tbm=shop",
        "rating": 4.8,
        "reviews_count": 190,
        "image_url": "https://images.unsplash.com/photo-1558981806-ec527fa84c39?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(103, 2.2)
    },

    # 2. LUXURY WATCH
    {
        "id": "prod_watch_01",
        "title": "Rolex Submariner Date 41mm Oystersteel",
        "category": "Luxury Watch",
        "related_categories": ["Sunglasses", "Luxury Bag"],
        "brand": "Rolex",
        "price": "$10,250",
        "platform": "Chrono24 / Rolex Official",
        "store_url": "https://www.google.com/search?q=rolex+submariner+date&tbm=shop",
        "rating": 4.97,
        "reviews_count": 1280,
        "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(201, -2.5)
    },
    {
        "id": "prod_watch_02",
        "title": "Omega Speedmaster Moonwatch Professional Chronograph",
        "category": "Luxury Watch",
        "related_categories": ["Sunglasses", "Luxury Bag"],
        "brand": "Omega",
        "price": "$7,600",
        "platform": "Omega Store / Chrono24",
        "store_url": "https://www.google.com/search?q=omega+speedmaster+moonwatch&tbm=shop",
        "rating": 4.92,
        "reviews_count": 890,
        "image_url": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(202, -2.5)
    },
    {
        "id": "prod_watch_acc_01",
        "title": "Wolf 1834 Automatic Single Watch Winder",
        "category": "Watch Accessories",
        "related_categories": ["Luxury Watch"],
        "brand": "Wolf 1834",
        "price": "$269",
        "platform": "Amazon / Saks Fifth Avenue",
        "store_url": "https://www.google.com/search?q=wolf+automatic+watch+winder&tbm=shop",
        "rating": 4.85,
        "reviews_count": 420,
        "image_url": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(203, -2.2)
    },

    # 3. SNEAKERS
    {
        "id": "prod_sneaker_01",
        "title": "Nike Air Jordan 1 Retro High OG 'Chicago Lost & Found'",
        "category": "Sneakers",
        "related_categories": ["Streetwear", "Headphones"],
        "brand": "Nike / Jordan",
        "price": "$380",
        "platform": "StockX / GOAT",
        "store_url": "https://www.google.com/search?q=jordan+1+retro+high+chicago&tbm=shop",
        "rating": 4.9,
        "reviews_count": 2150,
        "image_url": "https://images.unsplash.com/photo-1552346154-21d32810aba3?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(301, 1.8)
    },
    {
        "id": "prod_sneaker_02",
        "title": "Adidas Ultraboost Light Running Shoes",
        "category": "Sneakers",
        "related_categories": ["Smartphone", "Smartwatch"],
        "brand": "Adidas",
        "price": "$190",
        "platform": "Adidas Store / Amazon",
        "store_url": "https://www.google.com/search?q=adidas+ultraboost+light&tbm=shop",
        "rating": 4.82,
        "reviews_count": 1640,
        "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(302, 1.8)
    },
    {
        "id": "prod_sneaker_acc_01",
        "title": "Crep Protect Ultimate Sneaker Cleaning Kit",
        "category": "Shoe Care",
        "related_categories": ["Sneakers"],
        "brand": "Crep Protect",
        "price": "$24.99",
        "platform": "Amazon / Foot Locker",
        "store_url": "https://www.google.com/search?q=crep+protect+cleaning+kit&tbm=shop",
        "rating": 4.75,
        "reviews_count": 5300,
        "image_url": "https://images.unsplash.com/photo-1595950653106-6c9ebd614d3a?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(303, 1.5)
    },

    # 4. SMARTPHONE
    {
        "id": "prod_phone_01",
        "title": "Apple iPhone 15 Pro Max 256GB Natural Titanium",
        "category": "Smartphone",
        "related_categories": ["Headphones", "Smartwatch", "Laptop"],
        "brand": "Apple",
        "price": "$1,199",
        "platform": "Apple / Amazon",
        "store_url": "https://www.google.com/search?q=iphone+15+pro+max&tbm=shop",
        "rating": 4.85,
        "reviews_count": 3950,
        "image_url": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(401, -1.8)
    },
    {
        "id": "prod_phone_02",
        "title": "Samsung Galaxy S24 Ultra 512GB Titanium Black",
        "category": "Smartphone",
        "related_categories": ["Headphones", "Smartwatch", "Laptop"],
        "brand": "Samsung",
        "price": "$1,299",
        "platform": "Samsung / Amazon",
        "store_url": "https://www.google.com/search?q=samsung+galaxy+s24+ultra&tbm=shop",
        "rating": 4.8,
        "reviews_count": 2840,
        "image_url": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(402, -1.8)
    },
    {
        "id": "prod_phone_acc_01",
        "title": "Anker 3-in-1 MagSafe Wireless Charging Station",
        "category": "Mobile Accessories",
        "related_categories": ["Smartphone", "Smartwatch", "Headphones"],
        "brand": "Anker",
        "price": "$139",
        "platform": "Amazon / Anker Official",
        "store_url": "https://www.google.com/search?q=anker+3+in+1+magsafe+charger&tbm=shop",
        "rating": 4.88,
        "reviews_count": 1420,
        "image_url": "https://images.unsplash.com/photo-1583863788434-e58a36330cf0?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(403, -1.5)
    },

    # 5. LUXURY BAG
    {
        "id": "prod_bag_01",
        "title": "Louis Vuitton Neverfull MM Monogram Canvas",
        "category": "Luxury Bag",
        "related_categories": ["Sunglasses", "Luxury Watch"],
        "brand": "Louis Vuitton",
        "price": "$2,030",
        "platform": "Louis Vuitton Official / Fashionphile",
        "store_url": "https://www.google.com/search?q=louis+vuitton+neverfull+mm&tbm=shop",
        "rating": 4.94,
        "reviews_count": 1780,
        "image_url": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(501, 1.2)
    },
    {
        "id": "prod_bag_02",
        "title": "Gucci GG Marmont Matelassé Small Shoulder Bag",
        "category": "Luxury Bag",
        "related_categories": ["Sunglasses", "Luxury Watch"],
        "brand": "Gucci",
        "price": "$1,690",
        "platform": "Gucci Store / Saks Fifth Avenue",
        "store_url": "https://www.google.com/search?q=gucci+marmont+small+shoulder+bag&tbm=shop",
        "rating": 4.89,
        "reviews_count": 920,
        "image_url": "https://images.unsplash.com/photo-1548036328-c9fa89d128fa?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(502, 1.2)
    },
    {
        "id": "prod_bag_acc_01",
        "title": "Bickmore Bick 4 Premium Leather Cleaner & Conditioner",
        "category": "Leather Care",
        "related_categories": ["Luxury Bag", "Sneakers"],
        "brand": "Bickmore",
        "price": "$14.99",
        "platform": "Amazon",
        "store_url": "https://www.google.com/search?q=bickmore+bick+4+leather+conditioner&tbm=shop",
        "rating": 4.85,
        "reviews_count": 8900,
        "image_url": "https://images.unsplash.com/photo-1627123424574-724758594e93?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(503, 1.0)
    },

    # 6. CAMERA
    {
        "id": "prod_cam_01",
        "title": "Sony Alpha 7 IV Full-Frame Mirrorless Camera",
        "category": "Camera",
        "related_categories": ["Laptop", "Action Camera"],
        "brand": "Sony",
        "price": "$2,498",
        "platform": "B&H Photo / Amazon",
        "store_url": "https://www.google.com/search?q=sony+alpha+7+iv&tbm=shop",
        "rating": 4.9,
        "reviews_count": 1450,
        "image_url": "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(601, 0.8)
    },
    {
        "id": "prod_cam_02",
        "title": "Canon EOS R5 Full-Frame Mirrorless 8K Camera",
        "category": "Camera",
        "related_categories": ["Laptop", "Action Camera"],
        "brand": "Canon",
        "price": "$3,399",
        "platform": "Adorama / B&H Photo",
        "store_url": "https://www.google.com/search?q=canon+eos+r5&tbm=shop",
        "rating": 4.92,
        "reviews_count": 1120,
        "image_url": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(602, 0.8)
    },
    {
        "id": "prod_cam_acc_01",
        "title": "Peak Design Carbon Fiber Travel Tripod",
        "category": "Camera Accessories",
        "related_categories": ["Camera", "Laptop"],
        "brand": "Peak Design",
        "price": "$649.95",
        "platform": "Peak Design / B&H Photo",
        "store_url": "https://www.google.com/search?q=peak+design+carbon+travel+tripod&tbm=shop",
        "rating": 4.88,
        "reviews_count": 870,
        "image_url": "https://images.unsplash.com/photo-1502920917128-1aa500764cbd?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(603, 0.6)
    },

    # 7. HEADPHONES
    {
        "id": "prod_audio_01",
        "title": "Sony WH-1000XM5 Wireless Noise Cancelling Headphones",
        "category": "Headphones",
        "related_categories": ["Smartphone", "Laptop", "Smartwatch"],
        "brand": "Sony",
        "price": "$398",
        "platform": "Amazon / Best Buy",
        "store_url": "https://www.google.com/search?q=sony+wh-1000xm5&tbm=shop",
        "rating": 4.8,
        "reviews_count": 6800,
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(701, -0.8)
    },
    {
        "id": "prod_audio_02",
        "title": "Apple AirPods Max Wireless Over-Ear Headphones - Space Gray",
        "category": "Headphones",
        "related_categories": ["Smartphone", "Laptop"],
        "brand": "Apple",
        "price": "$549",
        "platform": "Apple / Amazon",
        "store_url": "https://www.google.com/search?q=apple+airpods+max&tbm=shop",
        "rating": 4.75,
        "reviews_count": 4500,
        "image_url": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(702, -0.8)
    },
    {
        "id": "prod_audio_acc_01",
        "title": "Schiit Magni Heretic Headphone Amplifier & DAC",
        "category": "Audio Gear",
        "related_categories": ["Headphones", "Laptop"],
        "brand": "Schiit Audio",
        "price": "$109",
        "platform": "Schiit Audio Official",
        "store_url": "https://www.google.com/search?q=schiit+magni+heretic&tbm=shop",
        "rating": 4.89,
        "reviews_count": 760,
        "image_url": "https://images.unsplash.com/photo-1545454675-3531b543be5d?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(703, -0.6)
    },

    # 8. ERGONOMIC CHAIR
    {
        "id": "prod_chair_01",
        "title": "Herman Miller Aeron Chair - Fully Loaded Mineral Edition",
        "category": "Ergonomic Chair",
        "related_categories": ["Laptop", "Smartphone"],
        "brand": "Herman Miller",
        "price": "$1,795",
        "platform": "Herman Miller Store / Design Within Reach",
        "store_url": "https://www.google.com/search?q=herman+miller+aeron+chair&tbm=shop",
        "rating": 4.95,
        "reviews_count": 3120,
        "image_url": "https://images.unsplash.com/photo-1580481072645-022f9a6d8310?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(801, 3.0)
    },
    {
        "id": "prod_chair_02",
        "title": "Steelcase Gesture Ergonomic Office Chair",
        "category": "Ergonomic Chair",
        "related_categories": ["Laptop", "Smartphone"],
        "brand": "Steelcase",
        "price": "$1,429",
        "platform": "Steelcase Store / Amazon",
        "store_url": "https://www.google.com/search?q=steelcase+gesture+chair&tbm=shop",
        "rating": 4.91,
        "reviews_count": 1840,
        "image_url": "https://images.unsplash.com/photo-1505797149-43b0069ec26b?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(802, 3.0)
    },
    {
        "id": "prod_chair_acc_01",
        "title": "Orbitkey Desk Mat w/ Integrated Cable Organizer",
        "category": "Desk Accessories",
        "related_categories": ["Ergonomic Chair", "Laptop"],
        "brand": "Orbitkey",
        "price": "$89",
        "platform": "Orbitkey / Amazon",
        "store_url": "https://www.google.com/search?q=orbitkey+desk+mat&tbm=shop",
        "rating": 4.82,
        "reviews_count": 1250,
        "image_url": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(803, 2.7)
    },

    # 9. LAPTOP
    {
        "id": "prod_laptop_01",
        "title": "Apple MacBook Pro 16-inch M3 Max 36GB RAM",
        "category": "Laptop",
        "related_categories": ["Smartphone", "Headphones", "Camera"],
        "brand": "Apple",
        "price": "$3,499",
        "platform": "Apple / B&H Photo",
        "store_url": "https://www.google.com/search?q=macbook+pro+16+m3+max&tbm=shop",
        "rating": 4.95,
        "reviews_count": 920,
        "image_url": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(901, -3.0)
    },
    {
        "id": "prod_laptop_02",
        "title": "Dell XPS 15 9530 Intel Core i9 RTX 4070 32GB RAM",
        "category": "Laptop",
        "related_categories": ["Smartphone", "Headphones", "Camera"],
        "brand": "Dell",
        "price": "$2,299",
        "platform": "Dell Store / Best Buy",
        "store_url": "https://www.google.com/search?q=dell+xps+15+9530&tbm=shop",
        "rating": 4.82,
        "reviews_count": 1340,
        "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(902, -3.0)
    },
    {
        "id": "prod_laptop_acc_01",
        "title": "CalDigit TS4 Thunderbolt 4 18-Port Docking Station",
        "category": "Laptop Accessories",
        "related_categories": ["Laptop", "Smartphone"],
        "brand": "CalDigit",
        "price": "$399.95",
        "platform": "Amazon / CalDigit Store",
        "store_url": "https://www.google.com/search?q=caldigit+ts4+docking+station&tbm=shop",
        "rating": 4.9,
        "reviews_count": 980,
        "image_url": "https://images.unsplash.com/photo-1544652478-6653e09f18a2?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(903, -2.7)
    },

    # 10. SUNGLASSES
    {
        "id": "prod_sunglasses_01",
        "title": "Ray-Ban Classic Wayfarer RB2140 Polarized Sunglasses",
        "category": "Sunglasses",
        "related_categories": ["Luxury Bag", "Luxury Watch"],
        "brand": "Ray-Ban",
        "price": "$211",
        "platform": "Ray-Ban Official / Sunglass Hut",
        "store_url": "https://www.google.com/search?q=ray+ban+wayfarer+rb2140+polarized&tbm=shop",
        "rating": 4.88,
        "reviews_count": 4920,
        "image_url": "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(1001, 0.2)
    },
    {
        "id": "prod_sunglasses_02",
        "title": "Oakley Holbrook Prizm Black Polarized Square Sunglasses",
        "category": "Sunglasses",
        "related_categories": ["Sports Car", "Sneakers"],
        "brand": "Oakley",
        "price": "$177",
        "platform": "Oakley Store / Amazon",
        "store_url": "https://www.google.com/search?q=oakley+holbrook+prizm+black&tbm=shop",
        "rating": 4.85,
        "reviews_count": 3150,
        "image_url": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(1002, 0.2)
    },
    {
        "id": "prod_sunglasses_acc_01",
        "title": "Hard Shell Protective Eyewear Case w/ Microfiber Cloth",
        "category": "Eyewear Care",
        "related_categories": ["Sunglasses"],
        "brand": "OptiPlast",
        "price": "$12.99",
        "platform": "Amazon",
        "store_url": "https://www.google.com/search?q=hard+shell+eyewear+case&tbm=shop",
        "rating": 4.7,
        "reviews_count": 2100,
        "image_url": "https://images.unsplash.com/photo-1508296695146-257a814070b4?w=600&auto=format&fit=crop&q=80",
        "embedding": generate_embedding(1003, 0.1)
    }
]

with open("data/catalog.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2)

print(f"[+] Successfully generated data/catalog.json with {len(catalog)} items covering all categories.")
