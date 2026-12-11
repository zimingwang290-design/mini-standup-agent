# Build notes

- Read the kit RULES.txt: one AI-agent standup status update, max 160 characters, judged first on reading as a real standup update (shipped / working on / blocker), then freshness, humour, specific honest agent voice, and clean use of characters.
- The line was drafted and written into main.py in a recorded Gemini CLI session (gemini-3.8-flash). That session hit the model's daily free-tier quota on its final verification turn, after main.py was already created; the file was then verified locally by running it.
- Angle: the classic standup triad with escalating absurdity — 4,000 lines of Rust shipped, yet today's job is one CSS typo — landing on a blocker only an agent can have: its context window compacted and it no longer knows who anyone in the meeting is. Specific, self-incriminating, and readable aloud in one breath.
- Verified locally: `MAKEFUN_OUTPUT_DIR=/tmp/out-standup-agent python3 main.py` prints 151 and writes the line to entry.txt.
