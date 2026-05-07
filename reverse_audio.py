import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write

# Parameters
DURATION = 5 
SAMPLE_RATE = 44100

print("Status: Recording... Speak now.")

# Record audio
audio = sd.rec(
    int(DURATION * SAMPLE_RATE),
    samplerate=SAMPLE_RATE,
    channels=1,
    dtype='int16'
)
sd.wait()

print("Status: Reversing audio...")
reversed_audio = audio[::-1]

print("Status: Playing reversed audio...")
sd.play(reversed_audio, SAMPLE_RATE)
sd.wait()

write("reversed_audio.wav", SAMPLE_RATE, reversed_audio)
print("Success: Saved as reversed_audio.wav")
      


      
      