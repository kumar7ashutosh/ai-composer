import music21
import numpy as np
import io
from scipy.io.wavfile import write as write_wav
from synthesizer import Synthesizer,Waveform

def note_to_frequencies(note_list):
    freqs=[]
    for note_str in note_list:
        try:
            note=music21.note.Note(note_str)
            freqs.append(note.pitch.frequency)
        except:
            continue

    return freqs

def generate_wav_bytes(notes_freq):
    synth=Synthesizer(osc1_waveform=Waveform.sine,osc1_volume=1.0,use_osc2=False)
    sample_rate=44100
    audio=np.concatenate([synth.generate_constant_wave(frq,0.5) for frq in notes_freq])
    buffer=io.BytesIO()
    write_wav(buffer,sample_rate,audio.astype(np.float32))
    return buffer.getvalue()


