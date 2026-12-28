# Skills changelog

Record of every change to the three verse-board skills (`theravada-verse-board`, `mahayana-verse-board`, `vajrayana-verse-board`) and to `3-TRANSFORMATIONS/design.md`. Newest on top. Add a line here whenever a rule changes.

## 28 Dec 2026

**All three traditions**
- Week files renamed to `Week <YYYY>-<NN> (<Mon> <YYYY>).md` so they sort by date (`build_board.py`, `check_used.py`, the three skills and `design.md` updated).

**Vajrayana**
- Added 10 short sūtra names chosen by Tenzin (Toh 100, 159, 180, 196, 214, 245, 263, 276, 310, 334) to `Sutra Short Names.md` and the table in the skill. Full Sanskrit titles still to be confirmed.
- Chinese titles: Toh 196 changed to 《文殊師利巡行經》 (T470) and Toh 334 to 《出家緣經》 (T791); Tenzin accepted Claude's wording where no Chinese title was found.
- Toh 334: Tibetan corrected to the full stanza and moved back to To decide for re-approval.

## 21 Dec 2026

**All three traditions**
- Candidate floor: every Candidates.md keeps at least 8 undecided verses (aim 10), not counting approved ones, and is topped up in the same turn after every update. Cause of the old failure: the list was only filled when a week was built, Mahayana and Vajrayana ended with 0 undecided, and Tenzin could only approve what he was shown.
- Variety of the list: different themes, at most 2 from one source (Vajrayana one per Toh), at least 5 sources; Mahayana at most 2 Dharmapada T210. 7-day test before showing.
- Variety priority: different themes AND different sources; theme never repeats in a week; a source may repeat (never on consecutive days) rather than a theme. Replaces the "3 days apart" rule.
- `check_used.py` now prints BOARD HEALTH for each tradition (approved, undecided, themes, sources, buildable or not) and fails below the floor.
- Run it at the start of every board message; report a shortfall only after testing the week with the new rule.

**Theravada**
- `build_board.py --propose` counted approved verses towards the 10, so a full Approved list produced no proposals; it now counts only undecided verses and tops up to 10 whenever fewer than 8 are left.

## 7 Dec 2026

**Theravada and Vajrayana (Chinese only; Mahayana unchanged)**
- New shared file `chinese-translation-style.md`: Traditional and Simplified Chinese follow the house style of Tenzin's POW/VOD prompt (fixed meter per verse, one source line = one Chinese line, ，。 couplets, classical rhythm with everyday words, canon wording only where a Chinese parallel is confirmed, vocabulary list, script checks). Source-name lines are not changed in any tradition.
- Week 50 Chinese redone for both traditions.
- `build_board.py`: after `opencc t2s`, 瞋 becomes 嗔 and 著 becomes 着.

## 5 Dec 2026

**All three traditions**
- A Week card is built only when every day in it has an approved verse. Fewer than that: no card, the approved verses wait in Candidates. Never use `--partial`.
- Skills live in this vault. Claude runs them from `4-SYSTEM/Skills/` and stores every improvement there, with a line here.

**All three traditions**
- Standing step: whenever Tenzin writes about the board, Claude checks all three Candidates files and builds a Week card as soon as a full week is approved (Vajrayana: long-name list first). `> Approve` counts as `> Approved` (the Theravada script accepts both).

**Vajrayana**
- Short-name step: every time 7 verses are approved, Claude first lists the sūtras that need a short Tibetan name, Tenzin gives the names, then the week card is built. `> Approve` is accepted as well as `> Approved`.

**All three traditions**
- Commit sync: `commit_sync.py` and the post-commit hook in `4-SYSTEM/hooks/` apply `> On hold` and `> Rejected` marks on commit. Held or rejected verses inside a Mahayana or Vajrayana Week card leave an `OPEN` day for Claude to refill. `> Release` under a held verse puts it back into Candidates (it was missing for Mahayana and Vajrayana; fixed 5 Dec). Switch on once with `git config core.hooksPath 4-SYSTEM/hooks`.

**All three traditions**
- Reject and hold rules. `> Rejected` (also after approval or once dated) moves the verse to `<Tradition>/Rejected/Rejected.md`, never proposed again. `> On hold` moves it to `<Tradition>/On Hold/Held.md` with a `Held on` date; back in the main pool, proposed again only after 60 days. Used verses never stay in Candidates.
- Theravada `build_board.py` now writes `Rejected/Rejected.md` and `On Hold/Held.md` and releases holds after 60 days. `scan_bo.py` and `scan_zh.py` leave out Week-note verses, rejected verses and fresh holds.

**Mahayana and Vajrayana**
- After a Week note is built, every verse dated in it is removed from `Candidates.md`. The Week 49 verses (5 each) were still listed as candidates and are now removed.

**Theravada**
- Before `--fill`, install the converter: `pip install --break-system-packages opencc-python-reimplemented`.
- After each update, check the Week note has every day and `Units/Board.md` shows no open days for it.
- Week 49 got its fifth verse (8 Dec, Udāna 2.7:6) after the first build had only four days.

**Mahayana**
- Source lines never carry a Sanskrit title, only the name and the Taishō number. A Sanskrit title may appear in a note only if it is attested, never a reconstructed one. T389 survives only in Chinese and is widely thought to be a Chinese composition, so it gets none.

## 4 Dec 2026

**Vajrayana**
- Scope written into the skill and enforced by `scan_bo.py`: Toh 8-30, 44, 45-93, 94-359 only (Buddha's words, sūtras only). Left out: Tengyur, Vinaya (for now), Tantra, Dhāraṇī, catalogue.
- The thirteen late-translated sūtras (གསར་འགྱུར།, Toh 31-43) are Tibetan translations of Pali texts, so they are out of the Vajrayana pool. Toh 37, 41 and 42 (with `en-toh37-84000.md` and a README) moved to `1-SOURCES/Text/Pali Source Text/Tibetan Translations of Pali/`.
- A text without an 84000 English translation may be used; candidates note when there is no English reference.
- New list `4-SYSTEM/Vajrayana-sources-to-add.md`: the 112 in-scope Toh not yet in the vault.

**Theravada**
- Open idea, not yet a rule: when a Pali verse has a clear parallel in the Tibetan texts of Toh 31-43, show the Tibetan as an extra language line. To be decided later.

## 3 Dec 2026

**All three traditions**
- Hard rule: Claude only proposes the best candidates; a human alone approves by typing `> Approved`. After a week is built, the next candidates are prepared automatically; extra approved verses carry over.
- Week names: `Week <number> (<Mon> <YYYY>).md`. 4 to 8 Dec 2026 = Week 49 (Dec 2026), then Week 50 (Dec 2026) and so on. A week across two months takes the month with more of its days; across two years, the year with more of its days, and the number restarts at 1 in the new year. The Theravada script does this (`wlabel`). The old `Week 1.md` files are replaced.
- The source name is the last line of every verse block (source verse and each translation), never above the verse.
- No `~` sign and no brackets in source names (plain text on the last line).
- Every line of the English verse (and the Vietnamese verse) starts with a capital letter. No double quotation marks in English text.
- The same sūtra (or text) and the same theme never twice in one week. If the pool truly runs out, repeats are allowed only with a gap of at least 3 days, never back to back.
- Every translation, and the source text, at most 350 characters.
- `design.md` has a "Naming and layout rules" section as the central reference.

**Theravada**
- Source names stay as already set (for example `Dīgha Nikāya 31:4`, in each language's script).
- `build_board.py` writes the source name at the end of each verse, strips “ ” from English, and names weeks with `wlabel`.

**Mahayana**
- Source names follow the Theravada format with the Taishō number and no brackets: `Dharmapada T210`, `Diamond Sūtra T235`, `Sūtra of Bequeathed Teachings T389`, `Sūtra on the Eight Realizations T779`; Chinese `《法句經》T210`; Vietnamese `Kinh Pháp Cú T210`. English names never start with "Chinese".
- The Sanskrit-name and short-name scheme does not apply to Mahayana.

**Vajrayana**
- Candidates carry a `**Tibetan title:**` line (full sūtra title from the colophon) under the Source line.
- The short Tibetan name is chosen only by Tenzin and reused for every verse of that sūtra. Approved names are kept in a table in the skill (Toh 269, 152, 156, 56, 127, 207, 160).
- English source name = the Sanskrit equivalent of the short Tibetan name in "X sūtra" style (for example Samādhirāja sūtra), plain text, no links. Other languages transliterate it into their script; Chinese uses the canonical title.
- Verses may be ཚིགས་བཅད། or ཚིགས་ལྷུག, with 4, 5 or 6 lines (more than 6 is too long). Candidates keep the source punctuation; only in the Week card, after approval, a ཚིགས་བཅད། stanza gets a double shad `།།` at the end of every line.
- Traditional Chinese: one line per Tibetan line (usually five characters each).

**Portable skills (anyone can run them)**
- `scan_zh.py` and `scan_bo.py` now take the vault path (and an output folder) as arguments; no paths tied to one computer.
- `scan_bo.py` has the Buddha-speaker filter and the used-verse filter built in (reads `used.md` and the Vajrayana Week files), so no outside files are needed.
- Pools are regenerated on demand and not stored in the vault.

**Wider scan and repeat rule (Mahayana and Vajrayana)**
- Rule written in both skills: search the whole source text for a different sūtra first; if none is left, the same sūtra or theme may repeat in a week only with at least 3 days between, never back to back.
- `scan_bo.py`: Buddha-speaker check widened to བཀའ་སྩལ as well as གསུངས (21 candidates became 374 before reading).
- Mahayana skill notes that the Āgama files hold prose only, so Āgama candidates are single Buddha sentences.
- 2026-12-05: Vajrayana: added `3-TRANSFORMATIONS/Vajrayana/Sutra Short Names.md` (short Tibetan name, full colophon title, Sanskrit, Chinese for every sūtra); a new short name is recorded there and in the skill table. Toh 129 short name chosen by Tenzin: ཞི་བ་རྣམ་པར་ངེས་པའི་ཏིང་ངེ་འཛིན་གྱི་མདོ། (Praśāntaviniścaya-samādhi sūtra). Week 50 card built; used verses removed from Candidates.
- 2026-12-06: Theravada: Sinhala (`si`) and Bengali (`bn`) added as languages for every verse dated 7 Dec 2026 or later; earlier verses unchanged. `build_board.py` writes them after Marathi (optional keys, Sinhala and Bengali titles, Bengali numerals); SKILL.md and design.md updated; Week 49 days 4 and 5 filled. Mahayana and Vajrayana not changed (Tenzin asked for Theravada).
- 2026-12-08: Vajrayana: `Sutra Short Names.md` is the master for short Tibetan names; read it fresh before every card. Toh 127 changed to ཏིང་ངེ་འཛིན་རྒྱལ་པོའི་མདོ། in the skill table and in Week 49.
- 2026-12-08: Language order fixed for all three traditions in every Week card: source, then English, Tibetan, Traditional Chinese, Hindi, Nepali, Simplified Chinese, Russian, Thai, Burmese, Vietnamese, Marathi, Sinhala, Bengali (missing languages skipped). Rule added to the three skills and design.md; Vajrayana Weeks 49 and 50 reordered (Traditional Chinese now after English). Theravada and Mahayana cards already matched.
- 2026-12-08: Theravada: Tenzin hand-edits the Sujato English in Candidates and Week cards; edits are final. Rule added to the skill and design.md; `build_board.py --fill` now keeps an existing English block verbatim instead of regenerating it.
- 2026-12-08: Vajrayana: shad rule in Week cards: ཚིགས་བཅད། lines end `།།`, but a line ending in ག, ཀ or ཤ takes a space and a single `།`. Written in the skill and design.md; applied to Weeks 49 and 50 (one line changed, Toh 156 line 1).
- 2026-12-15: Vajrayana: Week 51 (16 to 22 Dec 2026) built. Seven short Tibetan names chosen by Tenzin (Toh 84, 158, 163, 165, 229, 315, 345) added to `Sutra Short Names.md` and the skill table.  Theravada Week 51 built too (Mahayana waits for more approvals).
- 2026-12-15: Vajrayana: Toh 160 short Tibetan name corrected to ཚངས་པ་ཁྱད་པར་སེམས་ཀྱིས་ཞུས་པའི་མདོ། (Tenzin's own earlier slip) in `Sutra Short Names.md`, the skill table and Week 49 Day 4. Toh 158 keeps ཚངས་པས་ཞུས་པའི་མདོ།, so the two no longer clash.
- 2026-12-15: Vajrayana: 84000 check made a standing step (Translation rules item 0 in the skill, and design.md). For every verse: read the 84000 file for context, meaning, notes and the English title, then write our own English from the Tibetan. Week 51 headings corrected to the 84000 titles (Toh 158, 165, 229, 345). Toh 257 English draft line 1 corrected after the check.
- 2026-12-15: Mahayana: four approved verses (T389 Contentment, T779 Generosity, T235 Wisdom, T210 Anger & Forbearance) were still in Candidates although dated in Weeks 49 and 50; removed. Rule added to the skill: compare approved verses with all Week notes before counting them.
- 2026-12-15: All traditions: used-verse index. New `3-TRANSFORMATIONS/Used Index.md` (every verse dated in Weeks 49 to 51, with an opening indicator) and `4-SYSTEM/Skills/check_used.py`, run before proposing candidates and before counting approvals, and with `--update` after each Week note. Rule added to the three skills, with a reminder to keep 8 to 10 undecided candidates in Candidates. Mahayana: 8 new undecided candidates added.
- 2026-12-15: Used index split into one file per tradition, each inside its own folder (`Theravada/Used Index Theravada.md`, `Mahayana/Used Index Mahayana.md`, `Vajrayana/Used Index Vajrayana.md`); `check_used.py` and the three skills updated. The combined `3-TRANSFORMATIONS/Used Index.md` is obsolete and can be deleted.
