from moviepy.editor import VideoFileClip, CompositeVideoClip
from moviepy.video.fx.all import crop
import os

def get_video_duration(video_path: str) -> float:
    """Returns the duration of the video in seconds."""
    with VideoFileClip(video_path) as video:
        return video.duration

def crop_9_16(clip):
    """Crops a clip to 9:16 aspect ratio (center crop)."""
    w, h = clip.size
    target_ratio = 9 / 16
    
    # If already vertically tall enough or too wide, we crop width
    # Target width
    target_w = int(h * target_ratio)
    
    if target_w > w:
        # This means the video is too tall? No, target_w > w means we need more width than available to keep h.
        # Actually usually video is 16:9 (Landscape). w > h.
        # We want to keep h and crop w.
        target_w = int(h * 9 / 16)
        x_center = w / 2
        x1 = x_center - (target_w / 2)
        x2 = x_center + (target_w / 2)
        return crop(clip, x1=x1, y1=0, x2=x2, y2=h)
    else:
        # Normal case for landscape to portrait
        x_center = w / 2
        x1 = x_center - (target_w / 2)
        x2 = x_center + (target_w / 2)
        return crop(clip, x1=x1, y1=0, x2=x2, y2=h)

def create_clip(video_path: str, start_time: float, end_time: float, output_path: str):
    """
    Extracts a subclip, crops it to vertical, and saves it.
    MVP: Basic center crop, no captions yet to avoid ImageMagick dependency issues initially.
    """
    with VideoFileClip(video_path) as video:
        # Cut
        clip = video.subclip(start_time, end_time)
        
        # Crop 9:16
        final_clip = crop_9_16(clip)
        
        # Resize to standard vertical resolution (optional, e.g., 1080x1920) if needed.
        # For now, just keeping cropped resolution.
        
        # Write
        final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

    return output_path
