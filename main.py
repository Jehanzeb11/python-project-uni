import os
import requests
from datetime import datetime
from pathlib import Path
from PIL import Image
import pyttsx3
import uuid

# Create outputs directory
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)

# Initialize TTS engine (offline)
tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 150)    # Speaking speed
tts_engine.setProperty('volume', 1.0)  # Full volume

def speak(text: str):
    """Simple function to speak text"""
    print(f"🔊 Speaking: {text}")
    tts_engine.say(text)
    tts_engine.runAndWait()

def generate_image(prompt: str):
    """Generate image using Pollinations.ai free API"""
    # Add UUID to prevent caching
    unique_prompt = f"{prompt} {uuid.uuid4()}"
    formatted_prompt = unique_prompt.replace(" ", "-").replace(",", "").replace("'", "")
    
    url = f"https://image.pollinations.ai/prompt/{formatted_prompt}?safe=true"
    
    print("🖼️ Generating image... (10-40 seconds)")
    
    try:
        response = requests.get(url, timeout=90)
        if response.status_code == 200:
            return response.content
        else:
            raise Exception(f"API returned {response.status_code}: {response.text}")
    except requests.exceptions.Timeout:
        raise Exception("Request timed out. Server might be slow.")
    except requests.exceptions.ConnectionError:
        raise Exception("Connection error. Check your internet.")

def text_to_image_and_speech():
    prompt = input("\nEnter your image prompt: ").strip()
    if not prompt:
        print("❌ No prompt entered.\n")
        return

    speak(prompt)  # Speak the prompt

    try:
        image_bytes = generate_image(prompt)

        # Save image
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = OUTPUT_DIR / f"image_{timestamp}.jpg"
        with open(filename, "wb") as f:
            f.write(image_bytes)

        print(f"✅ Image saved: {filename}")

        # Show image
        img = Image.open(filename)
        img.show()

    except Exception as e:
        print(f"❌ Failed to generate image: {e}\n")

def text_to_speech_only():
    text = input("\nEnter text to speak: ").strip()
    if not text:
        print("❌ No text entered.\n")
        return
    speak(text)

def show_menu():
    print("\n" + "="*50)
    print("🖼️🎤 Text-to-Image + Text-to-Speech Tool")
    print("="*50)
    print("1. Text-to-Speech only")
    print("2. Generate Image + Speak Prompt")
    print("3. Quit")
    print("-"*50)

def main():
    print("🖼️🎤 Welcome to the Free Text-to-Image & Speech Tool!")
    print("Powered by Pollinations.ai (free API) + pyttsx3 (offline TTS)\n")

    while True:
        try:
            show_menu()
            choice = input("Choose an option (1/2/3): ").strip()

            if choice == "1":
                text_to_speech_only()
            elif choice == "2":
                text_to_image_and_speech()
            elif choice == "3" or choice.lower() in ['quit', 'exit', 'q']:
                print("\n👋 Goodbye! \n")
                break
            else:
                print("❌ Invalid choice. Please enter 1, 2, or 3.\n")

        except KeyboardInterrupt:
            print("\n\n👋 Interrupted. Goodbye!")
            break

if __name__ == "__main__":
    main()