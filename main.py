"""Quick Sync, Forty Minutes Ago.

A one-line excuse for falling asleep in a meeting.
The joke turns on a familiar piece of office language:
someone promises a quick sync, and the calendar quietly
stretches that promise into forty minutes of drift.
The speaker does not blame boredom in the abstract.
Instead, the body itself becomes the injured party.
It files a formal complaint, as if sleep were paperwork.
That bureaucratic twist is the heart of the line.
A complaint suggests procedure, evidence, and a stamp.
Sleep, by contrast, is involuntary and a little shameful.
Putting the two together makes the excuse feel absurd.
The phrase in my defence opens like a courtroom plea.
Then the timeline does the quiet work of the setup.
Forty minutes is long enough to feel betrayed.
It is also specific enough to sound like testimony.
Quick sync promises brevity, urgency, and control.
The reality described is the opposite of all three.
So the body protests in the only language offices respect.
It does not yawn; it escalates through proper channels.
That escalation lets the sleeper sound almost principled.
The humour stays dry rather than broad or cartoonish.
No props, no snoring sound effects, no elaborate scene.
Just a meeting that outlived its own description.
And a body that responded with administrative action.
The entry is deliberately short enough to land at once.
One sentence carries setup, grievance, and punchline.
The final complaint arrives after the time has elapsed.
That delay mirrors the meeting itself, in miniature.
Revision note: the wording above was tightened so the
complaint, not the nap, gets the final emphasis.
"""

import os
from pathlib import Path

ENTRY = "In my defence, someone said 'quick sync' forty minutes ago and my body filed a formal complaint."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
