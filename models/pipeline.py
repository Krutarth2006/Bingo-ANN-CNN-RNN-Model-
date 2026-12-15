import time

from .cnn_detector import CNNFeatureExtractor
from .rnn_captioner import RNNCaptioner
from .ann_recommender import ANNRecommender

class VisualPulsePipeline:
    """
    Unified Multimodal Universal Deep Learning Pipeline:
    1. CNN: Universal Open-Vocabulary + 10-Category Fine-Tuned Object Detection & 128D visual feature vector extraction
    2. RNN: Dynamic Contextual Text & Technical Specification Synthesis
    3. ANN: Multimodal Fusion E-Commerce Vector Matching (CNN 128D Visual + RNN Textual Feature Tags)
    """
    def __init__(self, catalog_path="data/catalog.json", model_weights_path=None):
        # 1. Initialize CNN Model with fine-tuned weights and open-vocabulary capabilities
        self.cnn = CNNFeatureExtractor(weights_path=model_weights_path)
        self.cnn.eval()
        
        # 2. Initialize RNN Model
        self.rnn = RNNCaptioner(visual_dim=128)
        self.rnn.eval()
        
        # 3. Initialize ANN Recommender
        self.ann = ANNRecommender(catalog_path=catalog_path)
        
    def process_image(self, image_input, top_k_recommendations=6, generate_gradcam=True):
        """
        Executes full multimodal pipeline for ANY arbitrary input image:
        Input: PIL Image or image file path
        Returns dict containing CNN results, Grad-CAM heatmap, Multi-object detections, RNN text, and ANN recommendations.
        """
        start_time = time.time()
        
        # Step 1: CNN Processing (Universal Object Detection & Feature Extraction)
        cnn_start = time.time()
        detected_category, confidence, visual_embedding, top_3_candidates = self.cnn.extract_from_image(image_input)
        
        # Generate Grad-CAM Visual Heatmap
        gradcam_heatmap_b64 = None
        if generate_gradcam:
            try:
                gradcam_heatmap_b64 = self.cnn.generate_gradcam_heatmap(image_input)
            except Exception as e:
                gradcam_heatmap_b64 = None

        # Multi-Object Proposal Detection
        multi_objects = self.cnn.detect_multiple_objects(image_input)
        cnn_time = round((time.time() - cnn_start) * 1000, 2)
        
        # Step 2: RNN Processing (Sequential Text & Context Data Generation)
        rnn_start = time.time()
        rnn_generated_data = self.rnn.generate_description(visual_embedding, detected_category)
        rnn_time = round((time.time() - rnn_start) * 1000, 2)
        
        # Step 3: ANN Multimodal Processing (Fuses CNN 128D Visual Embedding + RNN Generated Text Tags)
        ann_start = time.time()
        ann_result = self.ann.find_similar_products(
            visual_embedding=visual_embedding,
            category_name=detected_category,
            rnn_context=rnn_generated_data,
            top_k=top_k_recommendations
        )
        ann_time = round((time.time() - ann_start) * 1000, 2)
        
        total_time = round((time.time() - start_time) * 1000, 2)
        
        return {
            "status": "success",
            "pipeline_timing": {
                "cnn_ms": cnn_time,
                "rnn_ms": rnn_time,
                "ann_ms": ann_time,
                "total_ms": total_time
            },
            "cnn_stage": {
                "detected_category": detected_category,
                "confidence_score": round(confidence * 100, 2),
                "top_candidates": top_3_candidates,
                "visual_embedding_sample": [round(float(v), 4) for v in visual_embedding[:8]],
                "embedding_dim": len(visual_embedding),
                "gradcam_heatmap": gradcam_heatmap_b64,
                "multi_objects": multi_objects
            },
            "rnn_stage": {
                "summary": rnn_generated_data["summary"],
                "full_description": rnn_generated_data["full_description"],
                "tags": rnn_generated_data["key_features"],
                "notes": rnn_generated_data["confidence_notes"]
            },
            "ann_stage": {
                "total_recommended": len(ann_result["all_products"]),
                "products": ann_result["all_products"],
                "direct_matches": ann_result["direct_matches"],
                "related_accessories": ann_result["related_accessories"],
                "tier2_title": ann_result["tier2_title"]
            }
        }

