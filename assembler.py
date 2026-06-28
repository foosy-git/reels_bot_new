import os
from moviepy.editor import VideoFileClip, AudioFileClip, concatenate_videoclips

def assemble_video(video_clips_paths, audio_path, output_path):
    print("Stitching video clips together...")
    
    clips = []
    for path in video_clips_paths:
        if os.path.exists(path):
            clips.append(VideoFileClip(path))
        else:
            print(f"Warning: {path} not found. Skipping.")
            
    if not clips:
        raise Exception("No video clips found to assemble.")
    
    final_video = concatenate_videoclips(clips, method="compose")
    
    if os.path.exists(audio_path):
        audio = AudioFileClip(audio_path)
        final_video = final_video.set_audio(audio)
    else:
        print("Warning: Audio file not found. Exporting silent video.")
    
    print(f"Exporting final video to {output_path}...")
    final_video.write_videofile(
        output_path, 
        codec="libx264", 
        audio_codec="aac", 
        fps=24,
        preset="fast"
    )
    
    for clip in clips:
        clip.close()
    if 'audio' in locals():
        audio.close()
    final_video.close()
    
    return output_path
