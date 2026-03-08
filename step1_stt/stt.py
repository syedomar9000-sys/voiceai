import threading
import pyaudio

from deepgram import DeepgramClient
from deepgram.core.events import EventType

DEEPGRAM_API_KEY = "1e9a8fc19cb1b76e5a866f0bec7a8dc08b15746d"

# Audio settings for microphone
RATE = 16000
CHANNELS = 1
CHUNK = 8192
FORMAT = pyaudio.paInt16

client = DeepgramClient(api_key=DEEPGRAM_API_KEY)

with client.listen.v1.connect(
    model="nova-3",
    language="en",
    encoding="linear16",
    sample_rate=RATE,
    channels=CHANNELS,
) as connection:
    ready = threading.Event()

    def on_message(result):
        event_type = getattr(result, "type", None)
        channel = getattr(result, "channel", None)
        if channel and hasattr(channel, "alternatives"):
            transcript = channel.alternatives[0].transcript
            is_final = getattr(result, "is_final", True)
            if transcript:
                print(f"✅ You said: {transcript}")

    connection.on(EventType.OPEN, lambda _: ready.set())
    connection.on(EventType.MESSAGE, on_message)

    def record_microphone():
        ready.wait()
        
        audio = pyaudio.PyAudio()
        microphone = audio.open(
            format=FORMAT,
            channels=CHANNELS,
            rate=RATE,
            input=True,
            frames_per_buffer=CHUNK
        )
        
        print("🎤 Microphone ready! Speak now...")
        
        try:
            while True:
                audio_data = microphone.read(CHUNK, exception_on_overflow=False)
                connection.send_media(audio_data)
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            microphone.stop_stream()
            microphone.close()
            audio.terminate()

    threading.Thread(target=record_microphone, daemon=True).start()

    print("🔌 Connecting to Deepgram...")
    connection.start_listening()