---
name: vajrayana-verse-board
description: Verse of the day for the Vajrayana stream from the Tibetan Kangyur sutras (many Toh numbers, not only the Udanavarga). Claude proposes only the best candidates; a human alone approves (types `> Approved`). Approved verses are dated and translated into English, Traditional and Simplified Chinese, Hindi, Nepali and Russian.
---

# Vajrayana verse board

**Hard rule, for every tradition: Claude proposes, a human approves.** Only a person typing `> Approved` under a heading in `3-TRANSFORMATIONS/Vajrayana/Candidates.md` approves a verse. Claude never adds, changes or infers that mark and never builds a week from unmarked verses.

One Tibetan verse a day. The source line is the original Degé Tibetan, copied from `1-SOURCES/Text/Tibetan Source Text/` (never typed from memory). No modern Tibetan rewrite. Shipped languages: English, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian. The English is our own, written from the Tibetan in the style of 84000, with the 84000 English only as a reference and never copied. Anything with copyright doubt is avoided. Use is non-commercial. All are Claude drafts labelled "Claude draft · check with a fluent reader".

## Sources
Mix many Toh sutras (`bo-toh<N>.md`), not only the Udanavarga (`bo-udanavarga.md`). Rotate across sutras. The same sūtra (Toh) never appears twice in one week, and the same theme never twice in one week, in the candidate list as well as in the Week card. Only if the pool truly runs out may a sūtra or theme repeat, and then with a gap of at least 3 days between the two (never back to back).

## Criteria for a candidate (all must hold)
- The Buddha is the speaker: the lead-in says the Blessed One spoke these verses (བཅོམ་ལྡན་འདས་ཀྱིས་ཚིགས་སུ་བཅད་པ་འདི་དག་གསུངས). Confirm against the 84000 English when it exists. Drop verses spoken by bodhisattvas, gods or others.
- One whole verse that makes sense alone; no dangling "that Buddha" references. It may be a ཚིགས་བཅད། stanza or a ཚིགས་ལྷུག verse, and may have 4, 5 or 6 lines. Do not search for 4-line stanzas only. More than 6 lines is too long: it will not fit 350 characters.
- Length: the Tibetan source and every translation must each be at most 350 characters (spaces and punctuation counted, line breaks as one space). Check this before proposing a candidate.
- Short enough for the card, plain useful teaching, ecumenical wording.
- Not in the used list (`3-TRANSFORMATIONS/used.md`: the 63 verses Tenzin pasted plus 9 Udanavarga verses) and not in `skip.txt`.
- Verified verbatim in the source file.

## Routine
1. Propose: scan with `scan_bo.py`, filter used verses and non-Buddha speakers, screen by the criteria, show the best 7 to 10 in `Candidates.md`.
2. The person marks each: `> Approved`, `> On hold`, `> Rejected`.
3. On update: move approved ones up, write the translations (each at most 350 characters), build the Week note (Wednesday to Tuesday; first set 4 to 8 Dec 2026 = `Week 49 (Dec 2026).md`) with dates. Prepare the next week's candidates automatically.
4. Date rules as Theravada: same theme not within 4 days, different themes in a week.

## Source names (same scheme as Udanavarga-rails)
Layout under each approved day, exactly like the Udanavarga cards:

```
<Tibetan verse, one line per Tibetan line>
~<short Tibetan name> ^bo-toh269-p18-1

#### English
<verse>
~Daśadigandhakāravidhvaṃsana

#### Hindi
<verse>
~दशदिगन्धकारविध्वंसन
```
- **Tibetan.** Candidates show the full Tibetan sūtra title exactly as in the sūtra's colophon, under the Source line, with an empty `**Short name:**` line. Tenzin alone chooses the short Tibetan name when he approves (for example by typing it on that line). Claude never invents or picks it. Once he has written it, Claude puts it after `~` at the end of the Tibetan verse and ends the line with the block id `^bo-toh<N>-<folio>-<n>`. If he leaves it empty, use the full title and ask.
- **English.** The `~` line is the Sanskrit title in Latin transliteration, short, taken from the sūtra's own Sanskrit colophon (for example Toh 269: Daśadigandhakāravidhvaṃsana). Not translated.
- **All other languages** copy the same style: the Sanskrit title transliterated into that language's script (Hindi, Nepali: Devanagari; Russian: Cyrillic). Traditional and Simplified Chinese use the canonical Chinese title of the sūtra if one is known, otherwise a transliteration, and Claude flags that for Tenzin. Add each form to a table in this file once he confirms it, so the next verse from the same sūtra copies it. Take a good look at `Udanavarga-rails/4-SYSTEM/Skills/tibetan-verse-translation/SKILL.md` for the pattern.
- All verses from one sūtra reuse the same names.

## Translation rules (from Udanavarga-rails, `tibetan-verse-translation`)
1. English: our own, written from the Tibetan, in the elevated style of a published verse translation, one line per Tibetan line, faithful, no added ideas. 84000 only as a reference; never copied or pasted.
2. Other languages are translated from the Tibetan with the English as guide, natural for an ordinary native reader, one verse line per Tibetan line where possible.
3. Traditional Chinese: classical canonical style, one line per Tibetan line (usually five characters each), no modern particles; Simplified is a plain script conversion (opencc `t2s`).
4. Every language at most 350 characters (spaces and punctuation counted, line breaks as one space), the Tibetan source included.
5. Order: English, Hindi, Nepali, Traditional Chinese, Simplified Chinese, Russian. Notes go in chat, not in the file. Never touch the Tibetan text, ids, dates or approval lines.
- Punctuation: in `Candidates.md` keep the Tibetan exactly as in the source. Only after Tenzin approves a verse, in the Week card, a ཚིགས་བཅད། stanza (equal-length lines) gets a double shad `།།` at the end of every line. Do not do this for ཚིགས་ལྷུག verses.

## Week names
Weeks are named `Week <number> (<Mon> <YYYY>)`: Week 49 (Dec 2026) = 4 to 8 Dec 2026, then Week 50 (Dec 2026), and so on. A week spanning two months takes the month with more of its days; across two years, the year with more of its days, and the number restarts at 1.
