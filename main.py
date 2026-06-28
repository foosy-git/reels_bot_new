import os
import brain
import video_gen
import audio_gen
import assembler
import uploader
import config

def main():
    os.makedirs(config.OUTPUT_DIR, exist_ok=True)
    
    print("--- Starting Instagram Reel Generation ---")
    
    # 1. Generate Script and Prompts
    print("\n1. Generating Brain Content...")
    content = brain.generate_reel_content()
    print(f"Generated Caption: {content.get('caption')[:50]}...")
    
    # 2. Generate Voiceover
    print("\n2. Generating Voiceover...")
    audio_path = os.path.join(config.OUTPUT_DIR, "voiceover.mp3")
    audio_gen.generate_voiceover(content['script'], audio_path)
    
    # 3. Generate Video Clips
    print("\n3. Generating Video Clips (Veo)...")
    clip_paths = []
    for scene in content['scenes']:
        scene_num = scene['scene_number']
        prompt = scene['visual_prompt']
        clip_path = os.path.join(config.OUTPUT_DIR, f"clip_{scene_num}.mp4")
        video_gen.generate_video_clip(prompt, clip_path)
        clip_paths.append(clip_path)
        
    # 4. Assemble Final Video
    print("\n4. Assembling Final Video...")
    final_video_path = os.path.join(config.OUTPUT_DIR, "final_reel.mp4")
    assembler.assemble_video(clip_paths, audio_path, final_video_path)
    
    # 5. Upload to Instagram
    print("\n5. Uploading to Instagram...")
    # NOTE: FB Graph API requires a public URL. You must upload to GCS first.
    pseudo_public_url = "https://storage.googleapis.com/your-bucket/final_reel.mp4"
    uploader.upload_to_instagram(pseudo_public_url, content['caption'])
    
    print("\n--- Done! ---")

if __name__ == "__main__":
    main()
