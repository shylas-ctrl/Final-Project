# This program simulates a Pomodoro timer using tkinter for the graphical user interface (GUI). It imports the time library
# for the actual timer functionality. 

# imports
import time
import tkinter as tk
from tkinter import ttk

# initialize time values for work and break timers
WORK_SECONDS = 25 * 60
BREAK_SECONDS = 5 * 60

# class 
class PomodoroApp:
    # class initialization method
    def __init__(self, root: tk.Tk):
        self.root = root
        root.title("Pomodoro")              # title
        root.resizable(False, False)        # disable resizing of the window

        self.mode = "Work"                  # set mode to work to start off
        self.remaining = WORK_SECONDS       # seconds left 
        self.end_time = 0.0                 # monotonic time when the timer hits 0
        self.running = False
        self.completed = 0

        # label in the program that says "Work"
        self.mode_label = tk.Label(root, text="Work", font=("Helvetica", 20))
        self.mode_label.pack(padx=40, pady=(20, 0))     # label dimensions

        # label for initial time display
        self.time_label = tk.Label(root, text="25:00", font=("Helvetica", 56, "bold"))
        self.time_label.pack(padx=40, pady=10)      # label dimensions

        # start initializing the buttons that the user can interact with
        buttons = tk.Frame(root)                # creating frame to hold buttons
        buttons.pack(pady=(0, 10))              # spacing, add 10 pixels of space below buttons
        self.start_btn = ttk.Button(buttons, text="Start", width=8, command=self.toggle)        # using ttk for modern look 
        self.start_btn.grid(row=0, column=0, padx=5)            # formatting             
        ttk.Button(buttons, text="Reset", width=8, command=self.reset).grid(row=0, column=1, padx=5)    # "reset" button config

        self.count_label = tk.Label(root, text="Pomodoros completed: 0")        # configure completed Pomodoro's label
        self.count_label.pack(pady=(0, 20))                 # formatting

    # --- display -------------------------------------------------------
    # refreshes the display to display correct time as time is counted
    def refresh(self):
        minutes, secs = divmod(self.remaining, 60)         # uses divmod to get the new time to display 
        # makes sure labels stay consistent
        self.time_label.config(text=f"{minutes:02d}:{secs:02d}")        
        self.mode_label.config(text=self.mode)                      
        self.count_label.config(text=f"Pomodoros completed: {self.completed}")

    # --- controls ------------------------------------------------------
    def toggle(self):
        # if the user pauses the timer, it changes the label to "Resume" and stops running
        if self.running:
            self.running = False
            self.start_btn.config(text="Resume")

        # if the user presses start, then the button is reconfigured to "Pause" and runs
        else:
            self.running = True
            self.end_time = time.monotonic() + self.remaining
            self.start_btn.config(text="Pause")
            self.tick()

    # resets the timer and resets all of the widgets to match
    def reset(self):
        self.running = False
        self.mode = "Work"
        self.remaining = WORK_SECONDS
        self.start_btn.config(text="Start")
        self.refresh()

    # --- the timer loop ------------------------------------------------
    # handles the timer
    def tick(self):
        if not self.running:        # if not running don't do anything
            return
        self.remaining = max(0, round(self.end_time - time.monotonic())) 
        self.refresh() 
        if self.remaining == 0:
            self.switch_mode()
        else:
            # re-check every 200 ms; display stays accurate because it
            # computes from end_time rather than counting ticks
            self.root.after(200, self.tick)

    # method to switch modes (work to break or vice versa)
    def switch_mode(self):
        self.root.bell()        # audio
        # changes the mode from work to break and changes the remaining time to the 
        # 5 minute break
        if self.mode == "Work":
            self.completed += 1
            self.mode = "Break"
            self.remaining = BREAK_SECONDS

        # handles work mode and sets the time to the work time
        else:
            self.mode = "Work"
            self.remaining = WORK_SECONDS
        self.end_time = time.monotonic() + self.remaining
        # resets the time and labels
        self.refresh()
        self.root.after(200, self.tick)  # keep running into the next phase

# run the program
if __name__ == "__main__":
    root = tk.Tk()
    PomodoroApp(root)
    root.mainloop()