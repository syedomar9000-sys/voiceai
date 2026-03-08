import pyaudio
import wave


audio = pyaudio.PyAudio()
stream = audio.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=1024)

print("Recording In 3 Seconds...")

frames = []   # list to store audio data


for i in range(0, 46):
    data = stream.read(1024)
    frames.append(data)

    print(f"Chunk {i} Capture size: {len(data)} bytes")
    print("Recording Finished.")

stream.stop_stream() #stop recording
stream.close()       # close the microphone system
audio.terminate()    # terminate the PortAudio system

with wave.open("test.wav", "wb")as f:
    f.setnchannels(1)
    f.setsampwidth(audio.get_sample_size(pyaudio.paInt16))
    f.setframerate(16000)
    f.writeframes(b"".join(frames))

print("Saved as test.wav — open it and listen!")


