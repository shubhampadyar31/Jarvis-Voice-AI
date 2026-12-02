import tkinter as tk
from tkinter import simpledialog
from PIL import Image, ImageTk
import sounddevice as sd
import soundfile as sf
import pyttsx3

def play_audio():
    data, samplerate = sf.read("iron-man-repulsor-157371.mp3")
    sd.play(data, samplerate)
    sd.wait()

def greet_user():
    user_name = simpledialog.askstring("Input", "Enter your name:")
    if user_name:
        engine = pyttsx3.init()
        engine.say(f"Hello, {user_name}")
        engine.runAndWait()

def start_action():
    play_audio()
    root.after(2000, greet_user)  # Delay to allow audio playback first

# Create main application window
root = tk.Tk()
root.title("Jarvis GUI")
root.geometry("600x600")

# Load and display the background image
gif_image = Image.open("jarvis_gif.gif")
gif_image = gif_image.resize((600, 600), Image.Resampling.LANCZOS)
gif_photo = ImageTk.PhotoImage(gif_image)
background_label = tk.Label(root, image=gif_photo)
background_label.place(relwidth=1, relheight=1)

# Start Button
start_button = tk.Button(root, text="Start", font=("Arial", 16), command=start_action)
start_button.pack(pady=20)

root.mainloop()
