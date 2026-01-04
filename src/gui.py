# gui.py
import tkinter as tk
from tkinter import ttk
import threading
import time
from engine import PedalboardEngine


class PedalboardGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Pedalboard")
        self.root.geometry("450x450")

        self.engine = PedalboardEngine()
        self.is_running = False  # Track if audio is active
        self.setup_ui()

    def setup_ui(self):
        # 1. Device Selection
        inputs, outputs = self.engine.get_devices()

        # tk.Label(self.root, text="--- AUDIO SETTINGS ---",
        #         font=('Arial', 10, 'bold')).pack(pady=10)

        tk.Label(self.root, text="Input Device:").pack()
        self.input_var = tk.StringVar(value=inputs[0] if inputs else "")
        self.input_menu = ttk.OptionMenu(
            self.root, self.input_var, self.input_var.get(), *inputs)
        self.input_menu.pack(pady=5)

        tk.Label(self.root, text="Output Device:").pack()
        self.output_var = tk.StringVar(value=outputs[0] if outputs else "")
        self.output_menu = ttk.OptionMenu(
            self.root, self.output_var, self.output_var.get(), *outputs)
        self.output_menu.pack(pady=5)

        # 2. Effects Sliders
        # tk.Label(self.root, text="--- EFFECTS ---",
        #         font=('Arial', 10, 'bold')).pack(pady=10)

        # Master Gain Slider (tk.Scale for visibility)
        tk.Label(self.root, text="Master Gain (dB)").pack()
        self.gain_slider = tk.Scale(
            self.root, from_=-30.0, to=10.0, resolution=0.1,
            orient="horizontal", showvalue=True,
            command=lambda v: self.engine.set_gain(float(v))
        )
        self.gain_slider.set(0.0)
        self.gain_slider.pack(fill="x", padx=40, pady=5)

        # Reverb Slider
        tk.Label(self.root, text="Reverb Size").pack()
        self.reverb_slider = tk.Scale(
            self.root, from_=0.0, to=1.0, resolution=0.01,
            orient="horizontal", showvalue=True,
            command=lambda v: self.engine.set_reverb(float(v))
        )
        self.reverb_slider.set(0.5)
        self.reverb_slider.pack(fill="x", padx=40, pady=5)

        # 3. Control Button
        self.status_label = tk.Label(
            self.root, text="Status: Ready", fg="gray")
        self.status_label.pack(pady=20)

        self.start_btn = tk.Button(self.root, text="Power On Engine", height=2, width=20,
                                   command=self.toggle_audio)
        self.start_btn.pack()

    def toggle_audio(self):
        if not self.is_running:
            self.is_running = True
            self.start_btn.config(text="Power Off Engine")

            selected_in = self.input_var.get()
            selected_out = self.output_var.get()

            def run_stream():
                try:
                    self.status_label.config(text="Status: LIVE", fg="green")
                    with self.engine.run(selected_in, selected_out):
                        # The Secret Sauce: Loop here instead of using wait_window
                        while self.is_running and self.root.winfo_exists():
                            time.sleep(0.1)  # Prevents the "Spinning Wheel"
                except Exception as e:
                    print(f"Audio Error: {e}")
                finally:
                    # Clean up the UI when the stream stops
                    self.is_running = False
                    self.root.after(0, lambda: self.status_label.config(
                        text="Status: Stopped", fg="red"))
                    self.root.after(0, lambda: self.start_btn.config(
                        text="Power On Engine"))

            # Run audio in background thread
            audio_thread = threading.Thread(target=run_stream, daemon=True)
            audio_thread.start()
        else:
            # If already running, this signal stops the 'while' loop above
            self.is_running = False


if __name__ == "__main__":
    root = tk.Tk()
    app = PedalboardGUI(root)
    root.mainloop()
