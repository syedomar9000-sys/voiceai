from email.mime import audio
from elevenlabs.client import ElevenLabs
import subprocess
import os
from dotenv import load_dotenv
load_dotenv()



client = ElevenLabs(api_key= os.getenv("ELEVENLABS"))

def speak(text):
    audio = client.text_to_speech.convert(
    text=text,
    voice_id="pNInz6obpgDQGcFmaJgB",
    model_id="eleven_multilingual_v2"
    )


    audio_bytes = b"".join(audio)

    print(f"Received {len(audio_bytes)} bytes of audio data")

    with open("output.mp3", "wb") as f:
        f.write(audio_bytes)
    print("Audio saved to output.mp3")

    
    subprocess.run(["mpg123", "output.mp3"])