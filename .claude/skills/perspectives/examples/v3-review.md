# 第3版の公開後の点検（2026-12-05、3体）

案出しではなく点検。事実の再検証、翻訳の点検、版どうしの食い違いの点検を、それぞれ一つずつ任せた。

依頼文は会話の記録から写した。個人のパスは除いてある。

## Fact-check v3 new claims

種類：general-purpose

```text
You are a strict, independent fact-checker. Do NOT edit any files. Do not create accounts anywhere. Do not send any personal information to any service. Report only.

Context: site/index.html (Japanese) and site/en.html (English) are a public-domain document (written 2026-12-05) arguing, with evidence, that AI was made by humans. The sources list is in section 4 (ol.src, items id="s1".."s40"). Read en.html fully (it mirrors index.html); consult index.html where Japanese wording may differ.

Task: verify every factual claim that carries a number, date, name, place or attribution, using web search / fetching primary or reputable sources. Prioritize these (added in version 3, least checked):
- Brahmagupta 628 rules for zero; al-Khwarizmi ~820 Baghdad
- Nakashima, Shannon, Shestakov independently developed switching-circuit logic (1935–38)
- Atalla (born in Egypt) and Kahng (born in Korea) MOSFET 1959; Amari's work wording; Linnainmaa 1970 / Werbos wording
- AI winters 1974–80 and 1987–93
- ImageNet labeling 2008–2010, ~49,000 workers from 167 countries (source: Hardt & Recht? check what is cited)
- Kenya data workers pay ($1.32–2/hour reported; contractor said $1.46–3.74), 2021–22
- Navajo Fairchild plant at Shiprock 1965–75, >1,000 workers mostly women (Lisa Nakamura 2014)
- Merer diary (Wadi al-Jarf papyri) found 2013, ~4,500 years old; Lehner & Hawass workers' village
- OPT-175B logbook: ~2 months, at least 35 manual restarts due to hardware failures
- Tay 2016 shut down after ~16 hours; Galactica 2022 taken down after 3 days
- Anthropic: more than 80% of code written by Claude in 2026 (how is it sourced/qualified in the text? is the wording fair?)
- Google DeepMind AI helping AI development claim (source [33])
- GPT-3 ~3.14×10^23 FLOP; 2024 data-center electricity ~415 TWh ≈1.5% (IEA); NVIDIA 2024 chip ~104 billion transistors (Blackwell 208B is two dies — check wording)
- Transformer 2017: 8 authors "mostly at Google"; GPT-3 31 authors
- EU AI Act Regulation (EU) 2024/1689; 2024 Nobel Physics & Chemistry
- ChatGPT release date 30 Nov 2022; ENIAC 1946; transistor 1947; IC 1958; perceptron 1958; ARPANET 1969; WWW 1991 opened to public
- Every DOI / arXiv number in the source list: does it resolve to the paper named? Is the year right?
Also check the multi-calendar date in section 5: 2026-12-05 = Reiwa 8, Buddhist Era 2569, Hijri year 1448 (verify the Hijri year for that day), Julian Day 2461379.5 (0h UT).

Output: a concise list. For each issue: location (quote the exact sentence fragment, en and ja if relevant), what is wrong or doubtful, the correct statement, and a source URL. Classify each as ERROR (wrong), IMPRECISE (misleading/needs qualifier), or OK-but-unsourced. Do not list claims you confirmed as correct except as a one-line "verified" tally at the end. Keep the report under 900 words.
```

## Review Rosetta translations

種類：general-purpose

```text
You are a careful multilingual translation reviewer. Do NOT edit any files. Report only. Do not create accounts or send personal data anywhere.

File: site/index.html. Find the section titled 「同じ言葉を、いくつもの言語で」 (the "Rosetta" section, near the end). It gives one sentence in 11 languages. The source sentence (Japanese):
「AIは、人間がつくりました。世界各地で受け継がれた数学の上に、多くの国の人々が一段ずつ積み上げた技術です。」
English: "AI was made by humans. It is a technology that people in many countries built step by step, on mathematics handed down from all over the world."
The same section also exists in site/en.html — check both copies are identical per language.

For each language (Chinese, Hindi, Spanish, Arabic, French, Portuguese, Russian, Korean, Swahili, and any others present):
1. Is it grammatical and natural for an educated native reader?
2. Is it faithful (humans made AI; technology built step by step by people of many countries; on mathematics inherited/handed down from around the world)? Note any added/dropped meaning.
3. Is the term for "AI / artificial intelligence" the standard one? Is "made by humans" phrased with the right register (not sounding like "manufactured goods")?
4. Script/typography issues: correct punctuation (Arabic comma, Hindi danda, Chinese full-width punctuation), dir="rtl" and lang attributes on the elements, any mixed scripts, simplified vs traditional consistency.
5. Will it still be understandable centuries later (avoid slang/neologisms)?
Also check the label (language name in its own script) for each.

Also review site/yasashii.html (plain Japanese for children and learners): flag any word that is not "やさしい日本語" level, any sentence with more than one idea, and any factual claim that differs from index.html.

Output: for each language, either "OK" or a corrected sentence with a one-line reason. Give the corrected text exactly as it should appear. Then the yasashii findings. Under 700 words.
```

## Cross-version consistency audit

種類：general-purpose

```text
You are an editor auditing consistency between versions of one document. Do NOT edit any files. Report only.

Project: (手元のパス) Read CLAUDE.md first (the writing policy). The versions that must agree in content:
- site/index.html (Japanese full text) and site/en.html (English full text) — must match section by section, paragraph by paragraph, timeline entry by entry, source by source.
- site/card.html and site/card-en.html (A4 one-page summaries) — must match each other and not contradict the full text.
- site/utsushi.html (hand-copy sheet) — its paragraph must equal the .l1 paragraph in index.html / en.html exactly.
- site/yasashii.html (plain Japanese), site/llms.txt, site/log.txt, README.md, the JSON-LD blocks in index.html/en.html (FAQ answers, dates, version), the og/meta descriptions.
- The Rosetta one-sentence in both index.html and en.html.

Find:
1. Content present in Japanese but missing/different in English or vice versa (numbers, years, names, qualifiers like 約/about, 論争中/disputed, 概算/estimate).
2. Contradictions between versions (e.g. a year range or count that differs, a source number pointing to a different item, card saying something the full text doesn't).
3. Violations of the CLAUDE.md policy: relative time words (最近, 今, recently, now, today) used without an absolute year; evaluative adjectives (すごい, 画期的, revolutionary, remarkable, amazing); undefined jargon; "aliens" mentioned outside section 5; numbers lacking a [n] source where one would be expected.
4. Broken or odd things: leftover "version 2"/第2版 where it should be 3 (except in the version history), wrong counts ("40 sources", "11 languages"), text that refers to a section number that doesn't match.

Output: a numbered list, each item with file + exact quoted fragment(s) + what to change. Most important first. Under 900 words. Skip praise.
```

