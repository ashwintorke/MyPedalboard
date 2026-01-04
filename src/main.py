import sys
from engine import PedalboardEngine


def select_audio_device(device_list, device_type="input"):
    print(f"\n--- Available {device_type.upper()} Devices ---")
    for i, name in enumerate(device_list):
        print(f"[{i}] {name}")
    while True:
        try:
            choice = int(input(f"Select {device_type} index: "))
            if 0 <= choice < len(device_list):
                return device_list[choice]
        except ValueError:
            pass
        print("Invalid choice, try again.")


def main():
    engine = PedalboardEngine()
    inputs, outputs = engine.get_devices()

    selected_in = select_audio_device(inputs, "input")
    selected_out = select_audio_device(outputs, "output")

    # Use 'with' here. When the block ends, the stream stops automatically.
    try:
        print(f"\n>>> STARTING AUDIO: {selected_in} -> {selected_out}")
        with engine.run(selected_in, selected_out):
            input("\nProcessing live... Press ENTER to stop.\n")
    except RuntimeError as e:
        print(f"Hardware Error: {e}")


if __name__ == "__main__":
    main()
