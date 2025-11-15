import numpy as np
import soundfile as sf 
import librosa

from helper import _plot_signal_and_augmented_signal

#Проверяет, стерео или моно сигнал. Если стерео — конвертирует в моно.
def ensure_mono(signal):
    if signal.ndim > 1:
        signal = librosa.to_mono(signal.T)
    return signal
# Добавляет белый шум к аудиосигналу
def add_white_noise(signal, noise_factor):
    noise = np.random.normal(0, signal.std(), signal.size)
    return signal + noise_factor * noise
#Изменяет скорость воспроизведения аудиосигнала
def apply_time_stretch(signal, stretch_factor):
    return librosa.effects.time_stretch(signal, rate=stretch_factor)
#Изменяет высоту сигнала аудиосигнала
def pitch_scale(signal, sr, num_semitones):
    return librosa.effects.pitch_shift(signal, sr=sr, n_steps=num_semitones)
#меняет фазу сигнала на 180 
def invert_polarity(signal):
    return -signal
#Случайно изменяет громкость аудиосигнала
def random_gain(signal, min_gain_factor, max_gain_factor):
    gain_factor = np.random.uniform(min_gain_factor, max_gain_factor)
    return signal * gain_factor

if __name__ == "__main__":
    # Load audio
    signal, sr = sf.read('record_out.wav')
    signal = ensure_mono(signal)

    # Apply augmentations
    augmented_signal_noise = add_white_noise(signal, noise_factor=0.5)
    augmented_signal_stretch = apply_time_stretch(signal, stretch_factor=2.5)
    augmented_signal_pitch = pitch_scale(signal, sr, num_semitones=4)
    augmented_signal_inver = invert_polarity(signal)
    augmented_signal_gain = random_gain(signal, min_gain_factor=0.8, max_gain_factor=1.2)

    # Plot original and augmented signals
    _plot_signal_and_augmented_signal(signal, augmented_signal_noise, sr, 'White Noise Addition')
    _plot_signal_and_augmented_signal(signal, augmented_signal_stretch, sr, 'Time Stretching')
    _plot_signal_and_augmented_signal(signal, augmented_signal_pitch, sr, 'Pitch Scaling')
    _plot_signal_and_augmented_signal(signal, augmented_signal_inver, sr, 'Inversion of Polarity')
    _plot_signal_and_augmented_signal(signal, augmented_signal_gain, sr, 'Random Gain Adjustment')



    # Сохраняем любой аугментированный сигнал
    sf.write('1augmented_noise.wav', augmented_signal_noise, sr)
    sf.write('2augmented_stretch.wav', augmented_signal_stretch, sr)
    sf.write('3augmented_pitch.wav', augmented_signal_pitch, sr)
    sf.write('4augmented_inver.wav', augmented_signal_inver, sr)
    sf.write('5augmented_gain.wav', augmented_signal_gain, sr)
