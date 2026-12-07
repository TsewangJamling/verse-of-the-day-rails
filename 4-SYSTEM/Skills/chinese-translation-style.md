---
name: chinese-translation-style
description: House style for Traditional and Simplified Chinese in the Theravada and Vajrayana verse boards (from Week 50, 7 Dec 2026). Mahayana is not covered.
---

# Chinese translation style (Theravada and Vajrayana)

Source: Tenzin's POW/VOD translation prompt, adapted for Pali (Theravada) and Tibetan (Vajrayana). The Mahayana Chinese is not translated by this file. The source-name line (last line of each block) keeps its existing form in every tradition.

## Principle
Classical rhythm, everyday words. A reader who knows sutra chanting should find it familiar; an ordinary reader should not stop at a rare character. The source decides the meaning; the English is a check only.

## Lines and meter
1. One source line = one Chinese line. Never merge or split. A 4-line verse is 4 Chinese lines.
2. One meter for the whole verse, counted in characters (not punctuation).
   - Source lines of 7 or 8 syllables: 5 characters.
   - 9 syllables: 5, or 7 if 5 loses a key word.
   - 10 or more syllables: 7.
   - An 8-syllable Pali line may take 7 when the first lines carry a list that will not fit in 5 (AN 4.19:4 uses 7).
3. Punctuation, full-width only: line 1 ends ，, line 2 ends 。; lines 3 and 4 likewise. ？ may end a question line. Nothing else. No spaces inside lines.
4. Fit by dropping function words, never a content word, subject or key noun. If a line cannot fit, compress the image, not the doctrine.
5. Pali prose passages (SN, AN, MN prose) are not forced into lines: translate sentence by sentence in classical Chinese with ，。 and keep the order of clauses.

## Register
- Literary Chinese leaning classical. No 的 了 是 在 把.
- Fixed patterns, kept the same across parallel lines: simile 猶如 / 如; exhortation 當 + verb; "it is difficult to" 難得 / 難證 / 難遇; cause …故; doer …者; if 若; thus 如是.
- Keep every image (moon, banana, arrow, lamp, udumbara). Do not explain or modernise.

## Canon first
Use canonical Chinese wording only when the Chinese parallel has actually been found and matches the source (e.g. Iti 2:3 lines 1–2 = 《增壹阿含經》11.2, T125). If the parallel differs in a key word, follow the source and say so. If no parallel is found, translate fresh. Do not copy a modern translator's wording; keep ours different. In chat, after each week, list which verses are canon-matched and which are fresh (unverified), so Tenzin knows what to check with a fluent reader.

## Vocabulary
dukkha 苦; anicca 無常; anattā 無我; saṅkhārā 諸行; nibbāna 涅槃; mettā 慈; karuṇā 悲; dayā 悲愍; sati 念; samādhi / jhāna 禪定 (or 禪 in 5-character lines); paññā 智慧; saddhā 信; sīla 戒; bhikkhu 比丘; samaṇa 沙門; brāhmaṇa 婆羅門; arahant 阿羅漢; tathāgata 如來; dhamma 法 / 正法; saṅgha 僧; kamma 業; Māra 魔; vasala 賤人; kāpurisa 小人.
Tibetan: byang chub sems 菩提心; 'khor ba 輪迴; mya ngan las 'das pa 涅槃; rten 'brel 緣起; bag med 放逸; bag yod 不放逸; brtson 'grus 精進; bzod pa 忍辱 (忍 in 5-character lines); sems can 有情; dam chos 妙法 / 正法; dge 'dun 僧; dad pa 信 / 淨信.
Any other term: the established canonical Chinese term, never a descriptive paraphrase.

## Simplified Chinese
Convert the Traditional block with `opencc t2s`, then 瞋→嗔 and 著→着 (the build script does both). Check that the Simplified block has no Traditional character and the Traditional block no Simplified one (`opencc s2t` and `t2s` round trip). Typical slips: 万 胜 于 实 战 众 耻 净.

## Self-check
1. Every line has the same character count; line count equals the source.
2. No key noun of the source is missing.
3. Reads aloud in Chinese.
4. Terms match the vocabulary.
5. No script mixing, no doubled punctuation, no spaces inside lines.
6. Source-name line unchanged.
7. Each Chinese block at most 350 characters.

## Examples (Traditional)
- Pali 8-syllable lines, 5 characters (Dhp 276): 汝當自精勤，如來唯示道。入道得解脫，禪者離魔縛。
- Pali with canon couplet (Iti 2:3): 瞋恚之所染，眾生墮惡趣。正知此瞋已，智者能捨離。捨已不復來，終不還此世。
- Tibetan 7-syllable lines, 5 characters (Toh 56): 隨所親近友，隨所承事人。數數而依止，終成如彼人。
- Tibetan 11-syllable lines, 7 characters (Toh 124): 人中師子世間智，過去一切皆讚忍。未來欲利世間者，一切人尊當讚忍。
