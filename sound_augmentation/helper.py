import matplotlib.pyplot as plt
import numpy as np

def _plot_signal_and_augmented_signal(original_signal, augmented_signal, sr, title):
    """
    Plots original and augmented audio signals for comparison.
    """

    # Если длины разные (например после time stretch) — подгоним к минимальной
    min_len = min(len(original_signal), len(augmented_signal))
    original_signal = original_signal[:min_len]
    augmented_signal = augmented_signal[:min_len]

    time = np.linspace(0, min_len / sr, min_len)

    plt.figure(figsize=(12, 6))

    plt.subplot(2, 1, 1)
    plt.plot(time, original_signal)
    plt.title("Original Signal")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")

    plt.subplot(2, 1, 2)
    plt.plot(time, augmented_signal)
    plt.title(f"Augmented Signal: {title}")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")

    plt.tight_layout()
    plt.show()
