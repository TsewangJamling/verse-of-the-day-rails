---
title: Three traditions design (Theravada, Mahayana, Vajrayana)
status: proposal, 3 Dec 2026
---

# Verse of the Day: three-tradition system (proposal)

## 1. What each vault contributes

| Vault | Strength to keep | Weight to drop |
|---|---|---|
| verse-of-the-day-rails | Hard gates (Buddha-spoken, verbatim, whole, ecumenical wording), source import, candidate pools (pali / chinese / tibetan, about 250 KB, already gate-checked), termbase, dedupe set (148 day cards, previously-used), licensing register, citation chain 1-SOURCES to 3-TRANSFORMATIONS | One card file per day; one rail file per verse; 140 KB `log.md` of batch narrative; "propose, then a human confirms" on every pick; 7 app languages |
| Pali-Canon (VOD) | Units file with source, speaker, theme; Candidates (approve / hold / reject); weeks built with dates by script; theme rules by script; repo translations copied exactly; 350-character check | Pali only |
| Udanavarga-rails | Segmenting rules for Tibetan verse (stanza, syllable counts), used-verse marking, weekly sets, archive, sync check, character-count checks by script | Tibetan only; 9-language translation as a separate manual step |

## 2. Layout (inside verse-of-the-day-rails)

```
1-SOURCES/                   unchanged (Pali, Chinese, Tibetan texts + translations)
2-RAILS/Verses/              kept for the 148 existing cards; no new rail files
3-TRANSFORMATIONS/verse-of-the-day/
  _shared/   themes.md  termbase.md  selection-criteria.md  used.md (log + previously-used + old cards)
  theravada/ (ལྷོ་བརྒྱུད་ནང་བསྟན།)   Units.md  Candidates.md  Weeks/  Hold.md  Rejected.md
  mahayana/  (རྒྱ་བརྒྱུད་ནང་བསྟན།)   same files
  vajrayana/ (བོད་བརྒྱུད་ནང་བསྟན།)   same files
  archive/   day-001 ... day-148, old log, candidate-pool/ (kept, read-only)
4-SYSTEM/Skills/             verse-units · verse-board · verse-translate · verse-qa · (import skills as now)
```

One engine (`board.py`, the script already proven on the Pali board) reads a small config per tradition. The three traditions run the same steps and differ only in the table below.

| | Theravada | Mahayana | Vajrayana |
|---|---|---|---|
| Source language | Pali | Chinese (CBETA: Traditional script) | Tibetan (Degé, Udānavarga) |
| Main sources | Dhp, Ud, Iti, Snp, then DN/MN/SN/AN | T210, four Āgamas, Chinese Mahāyāna sūtras | Udānavarga Toh 326, Kangyur sūtras |
| Repo translations to copy | English (Sujato, CC0); Vietnamese (bilara, from the Pali-Canon vault, needs importing) | English only for 54 Āgama sūtras (Patton, CC0) | English: 84000, reference only (see decision 2) |
| Output languages | Pali + en, zh-Hant, hi, ne, zh-Hans, ru, th, my, vi, mr | Chinese source + en, zh-Hant, zh-Hans, vi | Tibetan source + en, zh-Hant, hi, ne, zh-Hans, ru |
| Everything not in the repo | Claude draft, labelled, from the source with the English as reference | same | same |

## 3. Pipeline (same for all three)

1. **Units** (`verse-units`): extract every eligible verse once, with source anchor, speaker, theme, repo text. Gates run by script. Seeded from the existing candidate pools.
2. **Candidates**: gate-passed verses wait under To decide; approved ones sit under Approved with their translations.
3. **Weeks** (`verse-board`): when enough approved verses exist, a week (Wednesday to Tuesday) is built with dates, theme rules checked by script.
4. **Translate** (`verse-translate`): the tradition's languages, repo text first, drafts second, length limits by script.
5. **QA** (`verse-qa`): scripted checks plus a back-translation pass by a separate pass.
6. Native review of drafts stays a separate queue per language and never sets `complete` automatically.

## 4. Less human approval

Move the decision from "read every verse" to "read the exceptions".

- **Gate report per verse, by script:** Buddha as speaker (collection or sutta frame); verbatim in the source; whole sentence or stanza; length; not used before; theme spacing; ecumenical wording; no tantra, Vinaya or scholastic text.
- **Cold-read test** (this would have caught Dhp 324): a separate pass reads only the English, with no context, and writes the message in one line. If it needs a name, a story or a neighbouring verse, the verse goes to On Hold ("needs context") automatically.
- **Tiers:** Tier 1 (Dhp, Ud, Iti, T210, Udānavarga, passing every gate and the cold read) is approved automatically. Tier 2 (prose suttas and Mahāyāna sūtras) is approved automatically only if it also passes the ecumenical check; a sample of one in five goes to the human. Tier 3 (anything flagged) goes to the human.
- **Weekly exceptions page** instead of 7 separate decisions. Default is publish; the human can hold or reject before the date.
- **Learning loop:** every hold or reject is recorded with a reason; repeated reasons become gates. When automatic and human decisions agree on at least 95 percent of the last 50, the sample shrinks.
- The real bottleneck after this is native review of the drafted languages, not verse approval.

## 5. Migration

- Pali-Canon `VOD/` moves under `theravada/` (weeks, dates and translations keep). Its board script becomes `board.py`.
- Udānavarga weeks (Weeks 1 and 2 archived, Week 3 pending) move under `vajrayana/`; segments become Units.
- candidate-pool files seed Units for each tradition; `rejected.md` seeds Rejected.
- The 148 day cards, `log.md` and `previously-used.md` become `used.md` (dedupe only).
- `verse-rail`, `verse-selection` and `candidate-tagging` are folded into `verse-units`; `translation-qa` into `verse-qa`.

## 6. Decisions needed

1. One verse per day for each tradition (three parallel daily streams)? This design assumes yes.
2. 84000 English is CC BY-NC-ND and the vault rule says reference-only, never shipped. For Vajrayana, ship our own English from the Tibetan (recommended) or ask 84000?
3. Source-language line: the vault rule ships a modern rendering of Chinese and Tibetan. With the new language lists, should Mahayana ship the verbatim Chinese plus a modern zh-Hant, and Vajrayana the verbatim Tibetan only?
4. Build order: Theravada first (nearly done), then Vajrayana, then Mahayana?
