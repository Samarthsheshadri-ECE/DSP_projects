# Project 01 — Audio Equalizer
### Digital Signal Processing | PES University ECE | Samarthsheshadri-ECE

---

## The Real World Problem

Every song you have ever heard on Spotify, YouTube, or a phone speaker has been processed by an equalizer. When you turn up the bass on your phone, cut the treble on your earphones, or hear a voice call sound different from music — that is an equalizer at work.

An equalizer takes a mixed audio signal containing thousands of frequencies all jumbled together, separates them into frequency bands, lets you control each band independently, and reconstructs the modified signal. The same math powers hearing aids, telephone networks, MP3 compression, noise cancellation, radio tuners, and 5G communications.

This project builds a fully working 3-band audio equalizer from scratch using pure DSP — no plugins, no shortcuts. Load any song, control bass, mids and treble independently, hear the difference, and see every step visualized in the frequency domain.

---

## What This Project Proved

This was not built by following a tutorial. Every concept was understood from first principles before a single line of code was written.

The telephone effect setting — cutting all bass and treble, keeping only 300Hz to 3000Hz — produces the exact sound of an old phone call. This is not a coincidence. Telephone networks historically transmitted only this frequency band to save bandwidth on copper wires. The same DSP filter recreates it perfectly.

When bass gain is set to zero, the FFT plot shows the low frequency mountain disappear completely. When treble is cut, the high frequency content vanishes from the spectrogram. The math and the sound match exactly. That is what understanding DSP actually looks like.

---

## DSP Concepts Used — From First Principles

### Signals and Sine Waves
Any signal in the real world — audio, radio waves, heartbeats, seismic activity — can be broken down into a sum of sine waves at different frequencies and amplitudes. This is Fourier's theorem and it is the foundation of everything in this project.

A sine wave is described by A sin(2 pi f t) where A is amplitude, f is frequency in Hz, and t is time. Every sound you hear is thousands of these added together simultaneously.

### Sampling and the Nyquist Theorem
The real world is continuous. Computers are discrete. To store audio digitally, we take snapshots of the signal at regular intervals — this is sampling. The number of snapshots per second is the sample rate in Hz.

Standard audio uses 44,100 Hz — 44,100 numbers stored per second of audio. The Nyquist theorem states that to accurately represent a frequency f, you must sample at least at 2f. This means the maximum representable frequency is always fs divided by 2, called the Nyquist frequency. At 44,100 Hz that gives 22,050 Hz — covering the full range of human hearing.

If a frequency exceeds the Nyquist limit it folds back and appears as a completely wrong frequency — this is aliasing. It is why helicopter blades appear to spin backwards on camera. The camera's frame rate is the sample rate, and the blade frequency exceeds it.

### Fourier Transform and FFT
The Fourier Transform converts a signal from time domain to frequency domain. In time domain a mixed audio signal looks like one messy complicated wave — you cannot see what is inside it. In frequency domain you can see every frequency component as a spike — its position tells you the frequency, its height tells you the strength.

The DFT computes this for discrete signals. The FFT is the same math computed using a smarter algorithm that is thousands of times faster. For 44,100 samples, DFT needs 2 billion calculations. FFT needs 680,000. Same result, fraction of the time. This is why real time audio processing is possible at all.

### Filters — LPF, HPF, BPF
A filter allows certain frequencies to pass and blocks others. There are three fundamental types used in this project.

A Low Pass Filter passes everything below the cutoff frequency and blocks everything above. It isolates bass — everything below 300 Hz passes, higher frequencies are blocked.

A High Pass Filter passes everything above the cutoff frequency and blocks everything below. It isolates treble — everything above 3000 Hz passes, lower frequencies are blocked.

A Band Pass Filter passes only frequencies within a specific range and blocks everything outside. It isolates mids — only 300 Hz to 3000 Hz passes through. This is exactly how a radio tuner works — you select a station and only that frequency band comes through while all others are blocked.

### Cutoff Frequency and Nyquist Normalization
The cutoff frequency is the boundary point where a filter starts blocking. In code, cutoff frequencies are normalized by dividing by the Nyquist frequency so they fall between 0 and 1. This is because filters do not know the sample rate — they understand fractions of the maximum possible frequency.

### Filter Order and Butterworth Filter
Filter order controls how sharply the filter cuts at the cutoff frequency. Higher order means steeper rolloff and cleaner separation between bands.

The Butterworth filter is designed to have a maximally flat response in the passband — no ripples or distortion on the frequencies it passes. Every frequency that makes it through comes out at exactly the same strength it went in. This is why professional audio equipment uses Butterworth filters — they are transparent and natural sounding.

This project uses order 4 Butterworth filters — the optimal balance between sharpness and stability for audio.

### Superposition
Because the filters are linear, the signal can be split into bands, each band processed independently, and then simply added back together. The result is identical to processing everything at once.

This one principle makes the entire equalizer architecture possible. Split into bass, mids and treble. Apply gains to each. Add back together. Done.

### IFFT
After processing in the frequency domain, the signal is converted back to time domain using the Inverse FFT. This reconstructs the actual audio waveform that can be played and saved as a file.

The complete DSP chain is: sample the signal, FFT to frequency domain, apply filters and gains, IFFT back to time domain, save as audio.

---

## Results — What the Plots Show

### Original Signal Time Domain
The raw song waveform over 10 seconds. You can see the music building, loud sections, quiet sections. This is the array of numbers from the wav file plotted over time.

### Equalized Signal Time Domain
The same song after the equalizer. The waveform shape changes depending on which bands were boosted or cut.

### Original FFT
The frequency X-ray of the song. A mountain of frequency content spread across the full spectrum — thousands of components from bass to treble all visible simultaneously. This is what a real song looks like in frequency domain compared to a simple 3 spike test signal.

### Equalized FFT
The same song after equalization. For the telephone effect the mountain is cut off sharply above 3000 Hz and below 300 Hz — only the middle band survives. You can see the filter working in the plot exactly as the math predicts.

### Separated Frequency Bands
The three filters in action — bass isolated in blue by LPF, mids in green by BPF, treble in orange by HPF. For the telephone effect bass and treble are near zero and only mids remain. For bass boost the blue band dominates. The superposition of these three bands equals the equalized signal.

### Spectrogram
Time on the x axis, frequency on the y axis, color representing energy — brighter means more energy at that frequency at that moment. You can see the full structure of the song — where beats hit, where vocals come in, where high frequencies are present. This is the same representation used by Shazam to fingerprint and identify songs.

---

## Experiments Performed

| Setting | Bass | Mids | Treble | Result |
|---|---|---|---|---|
| Bass boost | 3.0 | 1.0 | 0.3 | Heavy deep sound, felt in chest |
| Telephone effect | 0.0 | 2.0 | 0.0 | Sounds exactly like an old phone call |
| Kill bass | 0.0 | 1.0 | 1.0 | Thin, no depth, like a tiny speaker |
| Vocals only | 0.2 | 2.0 | 0.2 | Vocals and instruments pushed forward |
| Bright and harsh | 0.3 | 1.0 | 3.0 | Sharp, aggressive, high frequency heavy |

The telephone effect experiment was the most revealing. Setting bass and treble gain to zero and keeping only mids at 300Hz to 3000Hz produced the exact sound of a vintage telephone call — because that is precisely what telephone networks did. They transmitted only this band to save bandwidth. The DSP filter recreated it perfectly with three numbers.

---

## Real World Connections

| This Project | Real World |
|---|---|
| 3 sine waves mixed | Full song with thousands of frequency components |
| FFT revealing spikes | Shazam identifying a song in 3 seconds |
| LPF isolating bass | Subwoofer crossover circuit |
| BPF isolating mids | Telephone network bandwidth limitation |
| HPF isolating treble | Tweeter speaker driver |
| Gain control | Equalizer sliders on Spotify |
| Spectrogram | Audio fingerprinting and speech recognition |
| Butterworth filter | Professional studio equalizer hardware |
| Superposition | 5G separating multiple users on same channel |
| IFFT reconstruction | MP3 decoder rebuilding audio from compressed data |

---

## Tools
- Python 3
- NumPy — signal generation and FFT computation
- SciPy — Butterworth filter design and application
- Matplotlib — visualization of all plots
- Tested on a real 5 minute song at 44,100 Hz sample rate

---

## Key Insight

A real song has thousands of frequency components. This project used 3 sine waves to learn the concept clearly, then applied the identical code to a real song without changing anything. The same mathematics that runs in this 100 line Python script runs inside every equalizer, hearing aid, phone call, radio, and music streaming service on the planet.

Understanding why something works is more valuable than knowing how to run it.

---

*Samarthsheshadri-ECE | PES University ECE | DSP Projects Repository*
