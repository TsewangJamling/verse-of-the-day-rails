---
name: mahayana-verse-board
description: Verse of the day for the Mahayana stream from Chinese sources. Claude proposes only the best candidates; a human alone approves (types `> Approved`). Approved verses are dated and translated into English, modern Traditional Chinese, Simplified Chinese and Vietnamese.
---

# Mahayana verse board

**Hard rule, for every tradition: Claude proposes, a human approves.** Only a person typing `> Approved` under a heading in `3-TRANSFORMATIONS/Mahayana/Candidates.md` approves a verse. Claude never adds, changes or infers that mark and never builds a week from unmarked verses.

One Chinese verse a day. The source line is the original Chinese, kept whole and copied from `1-SOURCES/Text/Chinese Source Text/` (never typed from memory). Shipped languages: English, modern Traditional Chinese rewrite, Simplified Chinese (converted from the rewrite with opencc `t2s`), Vietnamese. All are Claude drafts labelled "Claude draft · check with a fluent reader". Use is non-commercial; CBETA texts are CC BY-NC-SA.

## Sources (Chinese Source Text)
Chinese Mahayana sutras come first and must appear regularly: Diamond Sutra, Lotus Sutra, Amitabha Sutra, Sutra of Bequeathed Teachings, Eight Realizations, Vimalakirti. Also the Chinese Dharmapada (T210) and the four Agamas (verses and short sayings). Rotate across them; do not default to T210.

## Criteria for a candidate (all must hold)
- The Buddha is the speaker. Drop words of Vimalakirti, bodhisattvas, devas, disciples or narrators.
- One whole verse (a four-line stanza) or ONE self-contained sentence, quoted in full, readable alone.
- Short: the English fits about 125 characters on the card; the Chinese is up to about 45 characters.
- Plain, useful teaching for a general Buddhist reader. Ecumenical wording (bodhicitta = awakening mind).
- Not already used, not in `skip.txt`, and its theme is not near the same theme within 4 days.
- Verified verbatim in the source file. Never write Chinese from memory.

## Routine
1. Propose: scan with `scan_zh.py` (4-clause verses and sentences), screen by the criteria, show the best 8 to 10 in `Candidates.md` under **To decide**, each with Chinese source and an own English draft. Put rejected finds in `Units/skip.txt`.
2. The person marks each: `> Approved`, `> On hold`, `> Rejected`.
3. On update: move approved ones up, write the modern Traditional rewrite, English, Simplified and Vietnamese (each at most 350 characters), and build `Week N.md` (Wednesday to Tuesday; first set 4 to 8 Dec 2026) with dates. After a week is built, prepare the next week's candidates automatically.
4. Same date rules as Theravada: same theme not within 4 days, different themes in a week.
5. Only the used list `3-TRANSFORMATIONS/used.md` decides what is used (Mahayana: none before 4 Dec).

## Source names (same scheme as Udanavarga-rails)
- Candidates show the full Chinese title under the Source line and an empty `**Short name:**` line. Tenzin alone chooses the short Chinese name when he approves. Claude never picks it. It goes after `~` at the end of the Chinese verse with its block id, then the translations follow in blocks (`#### English`, `#### Traditional Chinese`, ...), each ending with a `~` source line.
- **English:** the Sanskrit title in Latin transliteration (for example Vajracchedikā Prajñāpāramitā Sūtra). **Vietnamese:** the Vietnamese title in use (for example Kinh Kim Cang), flagged for Tenzin if unsure. **Traditional and Simplified Chinese:** the Chinese title itself, in 《 》. Add each confirmed form to a table here so later verses from the same sūtra copy it.
- Look at `Udanavarga-rails/4-SYSTEM/Skills/tibetan-verse-translation/SKILL.md` for the pattern.
