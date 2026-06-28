import os
import google.generativeai as genai
import config
import json
import requests
import xml.etree.ElementTree as ET
import random

genai.configure(api_key=config.GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

def get_trending_news():
    """Fetches trending news headlines using Google News RSS."""
    try:
        url = "https://news.google.com/rss"
        response = requests.get(url)
        root = ET.fromstring(response.content)
        
        headlines = []
        # Parse the XML to find all news item titles
        for item in root.findall('./channel/item'):
            title = item.find('title').text
            if title:
                headlines.append(title)
            
        # Return a random headline from the top 20 trending stories
        return random.choice(headlines[:20])
    except Exception as e:
        print(f"Error fetching news: {e}")
        return "Fascinating technology breakthroughs" # fallback

def generate_reel_content(topic=None):
    if not topic:
        print("Fetching trending news for the topic...")
        topic = get_trending_news()
        print(f"Selected Trending Topic: {topic}")
        
    prompt = f"""
    You are an expert Instagram Reel producer creating highly engaging, viral faceless news content.
    The breaking news topic is: "{topic}".
    The video is {config.VIDEO_DURATION_SECONDS} seconds long.
    Break it down into {config.NUM_SCENES} scenes ({config.SCENE_DURATION_SECONDS} seconds each).
    
    Return a JSON object with the following structure:
    {{
        "script": "The full spoken script without any scene breaks or visual cues. Make it dramatic, engaging, and summarize the news quickly. It must take exactly {config.VIDEO_DURATION_SECONDS} seconds to read aloud.",
        "scenes": [
            {{
                "scene_number": 1,
                "visual_prompt": "A highly detailed, cinematic text-to-video prompt for Google Veo. Describe lighting, camera motion, subject, and mood. Ensure it fits a 9:16 vertical aspect ratio."
            }}
        ],
        "caption": "The Instagram post caption including emojis and viral hashtags."
    }}
    """
    
    response = model.generate_content(prompt, generation_config={"response_mime_type": "application/json"})
    content = json.loads(response.text)
    
    # Store the topic in the content so the main script can log it
    content['topic'] = topic 
    return content

if __name__ == "__main__":
    # Test execution
    content = generate_reel_content()
    print(f"News Topic Selected: {content.get('topic')}")
    print(json.dumps(content, indent=2))
