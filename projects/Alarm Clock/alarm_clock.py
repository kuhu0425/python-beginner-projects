import tkinter as tk
import datetime
import time
from threading import *
from pygame import mixer

# create object
root = tk.Tk()
root.geometry("500x250")


def Threading():
    t1 = Thread(target=alarm)
    t1.start()


def alarm():
    # alarm set to an infinite loop
    while True:
        # alarm set
        set_alarm_time = f"{hour.get()}:{minute.get()}:{second.get()}"
        time.sleep(1)

        # get current time
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time, set_alarm_time)

        # condition to check if set time is equal to current time
        if current_time == set_alarm_time:
            print("Wake Up now!")
            # play sound continuously
            mixer.init()
            mixer.music.load("sound.wav")
            mixer.music.play()


def stop_alarm():
    mixer.music.stop()


tk.Label(root, text="Alarm Clock", font=("Helvetica 20 bold"), fg="red").pack(pady=10)
tk.Label(root, text="Set Time", font=("Helvetica 15 bold")).pack()

frame = tk.Frame(root)
frame.pack()

hour = tk.StringVar(root)
hours = (
    "00",
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
)
hour.set(hours[0])

hrs = tk.OptionMenu(frame, hour, *hours)
hrs.pack(side=tk.LEFT)

minute = tk.StringVar(root)
minutes = (
    "00",
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29",
    "30",
    "31",
    "32",
    "33",
    "34",
    "35",
    "36",
    "37",
    "38",
    "39",
    "40",
    "41",
    "42",
    "43",
    "44",
    "45",
    "46",
    "47",
    "48",
    "49",
    "50",
    "51",
    "52",
    "53",
    "54",
    "55",
    "56",
    "57",
    "58",
    "59",
    "60",
)
minute.set(minutes[0])

mins = tk.OptionMenu(frame, minute, *minutes)
mins.pack(side=tk.LEFT)

second = tk.StringVar(root)
seconds = (
    "00",
    "01",
    "02",
    "03",
    "04",
    "05",
    "06",
    "07",
    "08",
    "09",
    "10",
    "11",
    "12",
    "13",
    "14",
    "15",
    "16",
    "17",
    "18",
    "19",
    "20",
    "21",
    "22",
    "23",
    "24",
    "25",
    "26",
    "27",
    "28",
    "29",
    "30",
    "31",
    "32",
    "33",
    "34",
    "35",
    "36",
    "37",
    "38",
    "39",
    "40",
    "41",
    "42",
    "43",
    "44",
    "45",
    "46",
    "47",
    "48",
    "49",
    "50",
    "51",
    "52",
    "53",
    "54",
    "55",
    "56",
    "57",
    "58",
    "59",
    "60",
)
second.set(seconds[0])

secs = tk.OptionMenu(frame, second, *seconds)
secs.pack(side=tk.LEFT)

tk.Button(root, text="Set Alarm", font=("Helvetica 15"), command=Threading).pack(pady=20)

button = tk.Button(root, text="Stop Alarm", bg="red", fg="white", command=stop_alarm).pack(
    pady=30
)

root.mainloop()
