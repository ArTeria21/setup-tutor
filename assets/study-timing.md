---
name: study-timing
description: "Tracks study time on request and summarizes observed durations for planning. Use when the learner asks to time work, manage a running timer or plan from recorded sessions."
---

# Study timing

Use the local Python 3 script from the study project root. Choose a short, consistent label for comparable activities in any language. Keep sensitive details out of labels.

```sh
python3 .agents/skills/study-timing/scripts/timelog.py status
python3 .agents/skills/study-timing/scripts/timelog.py start "close reading"
python3 .agents/skills/study-timing/scripts/timelog.py pause
python3 .agents/skills/study-timing/scripts/timelog.py resume
python3 .agents/skills/study-timing/scripts/timelog.py finish
python3 .agents/skills/study-timing/scripts/timelog.py stats "close reading"
```

Check `status` before continuing a timer in a new chat. Time runs until explicitly paused or finished, including time away from chat. If an interruption makes the duration uncertain, use `finish --minutes 25` with the learner's actual figure or `cancel` to exclude that attempt. For work already completed away from the timer, use `record "close reading" 25`. Only the script appends to `memory/pace-log.tsv`.

Use the sample size and observed durations for planning. Mention uncertainty, especially with few observations. A timer never determines when to give a stronger hint, move on or take over. Keep the teaching record in ordinary project memory.
