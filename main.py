"""Cold Email Formula Any Sales Team Can Send — writes entry.txt only."""

ENTRY = """SUBJECTS — pick one:
1. {{company}} + {{trigger_short}}
2. how {{peer}} cut {{pain}} {{metric}}
3. still doing {{pain_task}} manually?
4. quick idea for {{team}}

EMAIL:
Hi {{first_name}} — saw {{trigger: e.g. hired 12 reps / opened an office}}. Teams then usually hit {{pain: slow ramp, patchy follow-up}} before headcount fixes it.

{{product}} helps {{peer_type}} {{result: cut ramp 31% in 6 weeks}} without {{tradeoff: another dashboard}}. Worth a look for {{company}}, or is {{pain_short}} handled?

Reply with one number (5 seconds): 1 = send the 2-minute teardown, 2 = bad timing, 3 = not mine (who owns it?). No call unless you ask.

— {{sender}}, {{role}}

FOLLOW-UP (day 3, new value):
Subject: made this for {{company}}
{{first_name}} — mapped 3 fixes for {{pain_short}} at {{company}} from {{trigger_short}}: {{fix_1}}, {{fix_2}}, {{fix_3}}. Reply "send" for the one-pager; steal what works. Not a priority? Reply 2 and I'll close the loop."""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
