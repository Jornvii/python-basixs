import time
import sys

minutes = int(input("Enter minutes: "))
seconds = minutes * 60

while seconds:
    mins, secs = divmod(seconds, 60)
    timer = f"{mins:02d}:{secs:02d}"
    print(timer, end="\r")  # update in same line
    time.sleep(1)
    seconds -= 1

print("\nCountdown complete! 🚀")