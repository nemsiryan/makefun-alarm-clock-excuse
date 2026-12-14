"""Write and print the alarm clock excuse entry."""

from pathlib import Path

text = 'I rang at 6:30, you slapped me into snooze three times, and by the fourth I assumed we were both calling in sick.'
target = Path("/output/entry.txt")
try:
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
except OSError:
    target = Path("entry.txt")
    target.write_text(text)
print(text)
