"""GUI client (tkinter). Run:  python app.py
Top row: Up / Down / Left / Right control buttons.
Area below: regular buttons - click one to toggle Subscribed / Unsubscribed."""
import tkinter as tk
from ButtonsApp.DirectionClass import Direction
from ButtonsApp.EventProcessorClass import EventProcessor
from ButtonsApp.ControlButtonClass import ControlButton
from ButtonsApp.RegularButtonClass import RegularButton


def main():
    root = tk.Tk()
    root.title("CS3610 Final - Observer + State")
    root.geometry("700x500")

    processor = EventProcessor()            # the Subject

    # control buttons
    bar = tk.Frame(root)
    bar.pack(side=tk.TOP, pady=8)
    for d in (Direction.UP, Direction.DOWN, Direction.LEFT, Direction.RIGHT):
        w = tk.Button(bar, text=d.name.capitalize(), width=8)
        cb = ControlButton(d, processor, w)
        w.config(command=cb.click)
        w.pack(side=tk.LEFT, padx=4)

    # movable regular buttons (Observers + State contexts)
    area = tk.Frame(root, bg="white")
    area.pack(fill=tk.BOTH, expand=True)
    for i, (x, y) in enumerate([(60, 60), (260, 160), (460, 260)], start=1):
        w = tk.Button(area, width=18)
        rb = RegularButton(f"Button {i}", x, y, processor, widget=w)
        w.config(command=rb.click)

    root.mainloop()


if __name__ == "__main__":
    main()
