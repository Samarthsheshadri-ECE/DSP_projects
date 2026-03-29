# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
import os

def generate_test_signal(duration=3, fs=44100):
    t = np.linspace(0, duration, int(fs * duration), endpoint=False)
    bass   = 0.6 * np.sin(2 * np.pi * 100  * t)
    mids   = 0.4 * np.sin(2 * np.pi * 1000 * t)
    treble = 0.2 * np.sin(2 * np.pi * 8000 * t)
    signal = bass + mids + treble
    return t, signal, fs

def load_audio(filepath=None):
    if filepath and os.path.exists(filepath):
        fs, data = wavfile.read(filepath)
        if data.ndim == 2:
            data = data.mean(axis=1)
        data = data / np.max(np.abs(data))
        t = np.linspace(0, len(data)/fs, len(data))
        print("Loaded:", filepath)
        print("Sample Rate:", fs, "Hz")
        print("Duration:", round(len(data)/fs, 2), "s")
        return t, data, fs
    else:
        print("No file found - using generated test signal")
        print("Bass: 100Hz | Mids: 1000Hz | Treble: 8000Hz")
        return generate_test_signal()

def compute_fft(signal, fs):
    N = len(signal)
    fft_result = np.fft.fft(signal)
    freqs = np.fft.fftfreq(N, d=1/fs)
    half = N // 2
    return freqs[:half], np.abs(fft_result[:half]) * 2 / N

def butter_filter(signal, fs, filter_type, low=None, high=None, order=4):
    nyq = fs / 2
    if filter_type == 'low':
        sos = butter(order, low / nyq, btype='low', output='sos')
    elif filter_type == 'high':
        sos = butter(order, high / nyq, btype='high', output='sos')
    elif filter_type == 'band':
        sos = butter(order, [low / nyq, high / nyq], btype='band', output='sos')
    return sosfilt(sos, signal)

def equalizer(signal, fs, bass_gain=1.0, mid_gain=1.0, treble_gain=1.0):
    bass   = butter_filter(signal, fs, 'low',  low=300)
    mids   = butter_filter(signal, fs, 'band', low=300, high=3000)
    treble = butter_filter(signal, fs, 'high', high=3000)
    equalized = (bass_gain * bass + mid_gain * mids + treble_gain * treble)
    equalized = equalized / np.max(np.abs(equalized))
    return equalized, bass, mids, treble

def visualize(t, original, equalized, fs, bass, mids, treble):
    fig, axes = plt.subplots(3, 2, figsize=(15, 10))
    fig.suptitle('Audio Equalizer - DSP Mini Project', fontsize=14, fontweight='bold')

    axes[0, 0].plot(t[:441000], original[:441000], color='steelblue', linewidth=0.8)
    axes[0, 0].set_title('Original Signal (Time Domain)')
    axes[0, 0].set_xlabel('Time (s)')
    axes[0, 0].set_ylabel('Amplitude')

    axes[0, 1].plot(t[:441000], equalized[:441000], color='tomato', linewidth=0.8)
    axes[0, 1].set_title('Equalized Signal (Time Domain)')
    axes[0, 1].set_xlabel('Time (s)')
    axes[0, 1].set_ylabel('Amplitude')

    freqs_orig, mag_orig = compute_fft(original, fs)
    freqs_eq,   mag_eq   = compute_fft(equalized, fs)

    axes[1, 0].plot(freqs_orig, mag_orig, color='steelblue')
    axes[1, 0].set_title('Original Signal (Frequency Domain / FFT)')
    axes[1, 0].set_xlabel('Frequency (Hz)')
    axes[1, 0].set_ylabel('Magnitude')
    axes[1, 0].set_xlim([0, fs/2])

    axes[1, 1].plot(freqs_eq, mag_eq, color='tomato')
    axes[1, 1].set_title('Equalized Signal (Frequency Domain / FFT)')
    axes[1, 1].set_xlabel('Frequency (Hz)')
    axes[1, 1].set_ylabel('Magnitude')
    axes[1, 1].set_xlim([0, fs/2])

    axes[2, 0].plot(t[:441000], bass[:441000],   label='Bass (0-300Hz)',    color='royalblue')
    axes[2, 0].plot(t[:441000], mids[:441000],   label='Mids (300-3kHz)',   color='seagreen')
    axes[2, 0].plot(t[:441000], treble[:441000], label='Treble (3k-20kHz)', color='darkorange')
    axes[2, 0].set_title('Separated Frequency Bands')
    axes[2, 0].set_xlabel('Time (s)')
    axes[2, 0].set_ylabel('Amplitude')
    axes[2, 0].legend()

    axes[2, 1].specgram(original, Fs=fs, cmap='inferno')
    axes[2, 1].set_title('Spectrogram (Time vs Frequency vs Energy)')
    axes[2, 1].set_xlabel('Time (s)')
    axes[2, 1].set_ylabel('Frequency (Hz)')

    plt.tight_layout()
    plt.savefig('equalizer_output.png', dpi=150, bbox_inches='tight')
    plt.show()
    print("Plot saved as equalizer_output.png")

if __name__ == "__main__":

    # Change song.wav to your actual wav file name
    t, signal, fs = load_audio("song.wav")

    BASS_GAIN   = 0.0
    MID_GAIN    = 2.0
    TREBLE_GAIN = 0.0

    print("Bass Gain:", BASS_GAIN)
    print("Mid Gain:", MID_GAIN)
    print("Treble Gain:", TREBLE_GAIN)

    equalized, bass, mids, treble = equalizer(
        signal, fs,
        bass_gain=BASS_GAIN,
        mid_gain=MID_GAIN,
        treble_gain=TREBLE_GAIN
    )

    wavfile.write('equalized_output.wav', fs, equalized.astype(np.float32))
    print("Saved equalized_output.wav")

    visualize(t, signal, equalized, fs, bass, mids, treble)

    print("Done!")
