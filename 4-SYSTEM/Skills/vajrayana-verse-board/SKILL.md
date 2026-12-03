---
name: vajrayana-verse-board
description: Verse of the day for the Vajrayana stream from the Tibetan Kangyur sutras (many Toh numbers, not only the Udanavarga). Claude proposes only the best candidates; a human alone approves (types `> Approved`). Approved verses are dated and translated into English, Traditional and Simplified Chinese, Hindi, Nepali and Russian.
---

# Vajrayana verse board

**Hard rule, for every tradition: Claude proposes, a human approves.** Only a person typing `> Approved` under a heading in `3-TRANSFORMATIONS/Vajrayana/Candidates.md` approves a verse. Claude never adds, changes or infers that mark and never builds a week from unmarked verses.

One Tibetan verse a day. The source line is the original Degé Tibetan, copied from `1-SOURCES/Text/Tibetan Source Text/` (never typed from memory). No modern Tibetan rewrite. Shipped languages: English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian. The English is our own, written from the Tibetan in the style of 84000, with the 84000 English only as a reference and never copied. Anything with copyright doubt is avoided. Use is non-commercial. All are Claude drafts labelled "Claude draft · check with a fluent reader".

## Sources
Mix many Toh sutras (`bo-toh<N>.md`), not only the Udanavarga (`bo-udanavarga.md`). Rotate across sutras; do not repeat the same Toh two days running.

## Criteria for a candidate (all must hold)
- The Buddha is the speaker: the lead-in says the Blessed One spoke these verses (བཅོམ་ལྡན་འདས་ཀྱིས་ཚིགས་སུ་བཅད་པ་འདི་དག་གསུངས). Confirm against the 84000 English when it exists. Drop verses spoken by bodhisattvas, gods or others.
- One whole stanza (4 lines of 7 or 9 syllables) that makes sense alone; no dangling "that Buddha" references.
- Short enough for the card, plain useful teaching, ecumenical wording.
- Not in the used list (`3-TRANSFORMATIONS/used.md`: the 63 verses Tenzin pasted plus 9 Udanavarga verses) and not in `skip.txt`.
- Verified verbatim in the source file.

## Routine
1. Propose: scan with `scan_bo.py`, filter used verses and non-Buddha speakers, screen by the criteria, show the best 7 to 10 in `Candidates.md`.
2. The person marks each: `> Approved`, `> On hold`, `> Rejected`.
3. On update: move approved ones up, write the translations (each at most 350 characters), build `Week N.md` (Wednesday to Tuesday; first set 4 to 8 Dec 2026) with dates. Prepare the next week's candidates automatically.
4. Date rules as Theravada: same theme not within 4 days, different themes in a week.
