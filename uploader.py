import requests
import config

def upload_to_instagram(video_url, caption):
    """Uploads a video to Instagram using the Facebook Graph API.
    Note: The FB Graph API requires the video to be hosted on a public URL.
    You will need to upload the local MP4 to a Google Cloud Storage bucket first 
    and pass the public URL to this function.
    """
    
    print("Uploading to Instagram...")
    
    # Step 1: Create a container for the video
    url = f"https://graph.facebook.com/v19.0/{config.IG_USER_ID}/media"
    
    payload = {
        'media_type': 'REELS',
        'video_url': video_url,
        'caption': caption,
        'access_token': config.FB_ACCESS_TOKEN
    }
    
    r = requests.post(url, data=payload)
    if r.status_code != 200:
        print(f"Error creating container: {r.text}")
        return False
        
    result = r.json()
    creation_id = result.get('id')
    
    # Step 2: Publish the container
    publish_url = f"https://graph.facebook.com/v19.0/{config.IG_USER_ID}/media_publish"
    publish_payload = {
        'creation_id': creation_id,
        'access_token': config.FB_ACCESS_TOKEN
    }
    publish_r = requests.post(publish_url, data=publish_payload)
    
    if publish_r.status_code == 200:
        print("Successfully published Reel to Instagram!")
        return publish_r.json()
    else:
        print(f"Error publishing: {publish_r.text}")
        return False
