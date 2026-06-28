from google.cloud import aiplatform
import config
import os
import requests

def generate_video_clip(prompt, output_filename):
    # Initialize Vertex AI
    aiplatform.init(project=config.GCP_PROJECT_ID, location=config.GCP_LOCATION)
    
    model_id = 'veo-3.1-lite'
    
    print(f"Generating video clip with {model_id} for prompt: {prompt}")
    
    try:
        from vertexai.preview.vision_models import VideoGenerationModel
        model = VideoGenerationModel.from_pretrained(model_id)
        response = model.generate_video(
            prompt=prompt,
            fps=24,
            duration_seconds=config.SCENE_DURATION_SECONDS,
            aspect_ratio="9:16"
        )
        
        with open(output_filename, "wb") as f:
            f.write(response.generated_video.read())
            
        return output_filename
    except Exception as e:
        print(f"Error generating video with Vertex AI: {e}")
        # In a real environment, you'd likely want to raise this exception or fallback to Imagen 3
        # raise e
        pass
