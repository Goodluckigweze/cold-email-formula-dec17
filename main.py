import os

ENTRY = """THE 3-3-12 COLD EMAIL: 3 subjects, 3 lines, 12 minutes
SUBJECTS (pick 1): 1) [Name], quick idea for [Company] 2) [Pain] at [Company]? 3) 12 minutes, [Name]?
LINE 1: Hi [Name], saw [trigger: launch/hire/post] at [Company] on [date]. Most [role]s lose [number] hours a week to [pain].
LINE 2: [Product] helped [similar company] cut [X] by [Y]% in [Z] days, without [feared effort]. Worth seeing if it fits [Company]?
LINE 3 (CTA): Open to 12 minutes Tuesday 10:30 or Thursday 14:00? Reply 1 or 2 and I will send the invite.
- [Your name], [Title]
FOLLOW-UP (Day 3): [Name], floating this up. If [pain] is not a priority, reply 'later' and I will close the loop. If it is, 12 minutes this week?
EXAMPLE: Maya, Northwind: 'Saw your Leeds depot open Monday. Fleet leads lose 6 hours a week to route calls; we cut that 31% in 21 days. Open to 12 minutes Tuesday 10:30?'
RULE: One pain, one proof, one ask. If a line does not earn the reply, cut it. Send Tue-Thu 08:10 their time, under 75 words."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip() == ENTRY
    for marker in ("SUBJECTS", "LINE 1", "LINE 2", "LINE 3 (CTA)", "FOLLOW-UP", "EXAMPLE", "RULE"):
        assert marker in ENTRY, marker
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
