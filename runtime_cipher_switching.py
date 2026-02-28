import tkinter as tk
from tkinter import ttk
import time
import random
import hashlib
import os
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms
from cryptography.hazmat.backends import default_backend


# -------------------------------
# Cipher Simulations
# -------------------------------

def ascon_sim(data):
    for _ in range(5000):
        hashlib.sha256(data).digest()
    return data[::-1]

def present_sim(data):
    for _ in range(2000):
        hashlib.md5(data).digest()
    return data[::-1]

def chacha20_encrypt(data):
    key = os.urandom(32)
    nonce = os.urandom(16)
    cipher = Cipher(algorithms.ChaCha20(key, nonce), mode=None, backend=default_backend())
    encryptor = cipher.encryptor()
    return encryptor.update(data)


# -------------------------------
# Adaptive Cipher Selector
# -------------------------------

def select_cipher(battery_level):
    if battery_level > 70:
        return "ASCON"
    elif battery_level > 40:
        return "PRESENT"
    else:
        return "ChaCha20"


# -------------------------------
# Performance Measurement
# -------------------------------

def measure(cipher_name, data):
    start = time.time()

    if cipher_name == "ASCON":
        ascon_sim(data)
    elif cipher_name == "PRESENT":
        present_sim(data)
    elif cipher_name == "ChaCha20":
        chacha20_encrypt(data)

    latency = (time.time() - start) * 1000
    energy = latency * 1.5

    return round(latency, 3), round(energy, 3)


# -------------------------------
# GUI Logic
# -------------------------------

def run_dashboard():
    data = b"SensorData:Temp=27.5C"
    battery = battery_slider.get()

    selected_cipher = select_cipher(battery)

    lat_ascon, en_ascon = measure("ASCON", data)
    lat_present, en_present = measure("PRESENT", data)
    lat_chacha, en_chacha = measure("ChaCha20", data)
    lat_adapt, en_adapt = measure(selected_cipher, data)

    result_label.config(text=f"Selected Cipher: {selected_cipher}")

    # Plot Graph
    fig.clear()
    ax = fig.add_subplot(111)

    ciphers = ["ASCON", "PRESENT", "ChaCha20", "Adaptive"]
    energies = [en_ascon, en_present, en_chacha, en_adapt]

    ax.bar(ciphers, energies)
    ax.set_ylabel("Energy (Simulated Units)")
    ax.set_title("Energy Comparison")

    canvas.draw()


# -------------------------------
# GUI Layout
# -------------------------------

root = tk.Tk()
root.title("Research Dashboard - Runtime Cipher Switching")
root.geometry("900x600")

title = tk.Label(root, text="Energy-Optimized Runtime Cipher Switching for IoT",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)

battery_label = tk.Label(root, text="Battery Level (%)")
battery_label.pack()

battery_slider = ttk.Scale(root, from_=0, to=100, orient="horizontal")
battery_slider.set(75)
battery_slider.pack(pady=5)

run_button = tk.Button(root, text="Run Adaptive Simulation", command=run_dashboard)
run_button.pack(pady=10)

result_label = tk.Label(root, text="Selected Cipher: ", font=("Arial", 12))
result_label.pack(pady=5)

fig = plt.Figure(figsize=(6, 4), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=root)
canvas.get_tk_widget().pack()

root.mainloop()