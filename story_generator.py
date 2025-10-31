import google.generativeai as genai
from PIL import Image
import os
from dotenv import load_dotenv
from gtts import gTTS
from io import BytesIO

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("GOOGLE_API_KEY not found in environment variables.")

genai.configure(api_key=api_key)

# <-- THE ONLY CHANGE: Use a current, stable model
model = genai.GenerativeModel("gemini-2.5-flash-lite") 

def generate_story(image_objects, style):
    if not image_objects:
        raise ValueError("No images provided for story generation.")
    elif len(image_objects) > 10:
        raise ValueError("A maximum of 10 images can be provided.")

    # Create a list where the text prompt and the image objects
    # are separate items.
    prompt_parts = [
        f"Create a story in the style of {style} based on these images of 250 words:",
    ]
    
    # Add all the PIL Image objects from your list
    prompt_parts.extend(image_objects)

    # Pass the entire list of parts to the model
    response = model.generate_content(prompt_parts)

    return response.text

def narrate_story(story_text, lang='en'):
    try:
        tts = gTTS(text=story_text, lang=lang, slow=False)
    except Exception as e:
        raise ValueError(f"Text-to-Speech generation failed: {e}")
    audio_bytes = BytesIO()
    tts.write_to_fp(audio_bytes)
    audio_bytes.seek(0)
    return audio_bytes