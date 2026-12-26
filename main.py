import os

excuse = (
    "Of course I turned inside out—when the 8:10 bus hit that pothole, "
    "for the first time in a hundred showers the rain was coming up."
)

if not 1 <= len(excuse) <= 200:
    raise ValueError("The excuse must fit the contest's character limit.")

output = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
with open(os.path.join(output, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(excuse)
