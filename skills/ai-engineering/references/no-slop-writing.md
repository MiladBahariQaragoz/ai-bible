# no-slop-writing.md — text that does not read as AI-generated

Rules first, sources at the end. "Tells" are ranked by how strongly people notice them. [V] = primary/reproducible source, [U] = secondary/opinion. Caveat: none of these prove AI authorship — all appear in human writing too; treat as signals, not proof. [V]

## 1. The tells, ranked

**Tier 1 — noticed instantly**
1. Inflated vocabulary: delve/delves, underscore(s), showcase(s), plus tapestry, evolving landscape, testament, pivotal, intricate, meticulously, realm, groundbreaking, foster, robust, seamless, harness, unleash, elevate, embark, leverage (as a verb). Studies measuring word frequency found "delves" up to ~28x overrepresented in LLM output vs human scientific text. [V]
2. "Not X but Y" / "not only X but also Y" / "It's not just X, it's Y" constructions.
3. Rule of three in every list ("authenticity, consent, and dignity").
4. Em-dashes (—) at all: the count in any delivered text must be 0; use a comma, colon, period or parentheses instead.
5. Sycophantic openers: "Great question!", "You're absolutely right!", "I'd be happy to help!".

**Tier 2 — noticed on a second read**
6. Hedging disclaimers ("it's important to note", "it's worth noting that").
7. Significance puffing: "plays a vital role", "serves as a testament", "reflects broader trends", "marks a pivotal moment".
8. Chatbot boilerplate and wrap-ups: "In conclusion, ...", "Overall, ...", recap endings, offers of further help tacked on.
9. Excessive boldface of key phrases; emoji used as headers or bullets.
10. Bullet overload: every paragraph becomes a list; short choppy parallel sentences.
11. Vague attribution: "experts believe", "studies suggest" with no named source.
12. Formal transition stacking: "Additionally,", "Moreover,", "Furthermore," one per sentence.

## 2. Positive rules

- Concrete over abstract: name the thing, the number, the file, the date. One specific detail beats three adjectives.
- Plain words: the shorter common word (help, not facilitate; use, not utilize; start, not embark).
- Varied rhythm: mix short and long sentences; avoid the same sentence shape back to back.
- Take a position: state an opinion with evidence, or say "I don't know" plainly.
- Cut filler: every sentence must change what the reader understands.
- Show, don't summarize: direct quotes and real examples instead of "this demonstrates that...".
- Match the reader's register: explain a technical term on first use only if this document's reader would not know it (a chat answer for a beginner yes, a README for developers no).

## 3. Per text type

- **Emails**: subject says the ask; first line is the point; one ask per email; no "I hope this email finds you well"; sign-off is just a name.
- **LinkedIn/social**: one idea, written like a person talking; no hook-gap; no emoji bullets; no "5 lessons" unless real and specific; end without an engagement-engineered question.
- **Essays/applications**: a real thesis in sentence one; specifics from the author's own experience; no generic "passion for excellence"; cut the recap paragraph.
- **Docs/READMEs**: task-oriented ("run X to do Y"); the most important command at the top; no marketing language; delete sections that only restate the intro; state each fact once (a number in the intro and again in a results table is a repeat); don't define terms developers already know (RAG, skill, CLI).
- **Chat answers**: answer first, then the why; no preamble ("Sure! Here's a detailed explanation..."); no trailing "let me know if you'd like me to elaborate" unless asked.
- **Reports**: hard length budget — one screen (350 words max) unless the reader explicitly asked for more; count with `wc -w` in the self-check and cut to fit. The main finding is ONE sentence, first; side metrics only when they change the decision; no filler opener ("All numbers are in. Here is the report"). Finding first — the first paragraph contains only the answer and what it means for the reader's decision (BLUF / pyramid principle), stated relative (+18%) or absolute (6.5% vs 5.5%) with n, and it also names any data excluded or caveat that changes how to read the numbers (e.g. "excluding the broken legacy source"); no meta opener before it. [V][V] Relevance test per sentence: would the reader decide or understand differently without it? If not, cut — process narration ("I searched…, then…"), tool logs, obvious background, "for completeness" parts. Every claim carries its evidence: numbers with units, n, dates, sources, a baseline comparison; numbers instead of adjectives; each claim marked proven or guessed with a confidence. [V] One short limitations/open-questions part; end with the decision or next step, never a recap.

## 4. Self-check before delivering any text

Run through the output once and fix every hit:
1. Search the text for Tier-1 words and constructions (delve, underscore, "not just X but Y", rule-of-three lists, sycophantic opener). Replace with plain equivalents. Count the em-dashes in the finished text, e.g. search for "—": the count must be 0, so replace every one with a comma, colon, period or parentheses.
2. Count sentences starting with Additionally/Moreover/Furthermore — merge or delete.
3. Check the last paragraph: if it only summarizes what was already said, delete it.
4. Check formatting: remove bold that isn't marking a genuinely key term; remove emoji; convert bullet lists back to prose where prose reads better.
5. Read it aloud (mentally): does any sentence sound like a press release? Rewrite it as you would say it.
6. Verify every claim has a source or is marked as your own opinion/uncertainty.

## Sources

- [V] Wikipedia:Signs of AI writing (CC BY-SA 4.0, paraphrased) — https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing
- [V] Kobak et al., "Delving into LLM-assisted writing in biomedical publications through excess vocabulary", Science Advances 2025 (delves r=28.0, underscores r=13.8, showcasing r=10.7) — https://arxiv.org/abs/2406.07016 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12219543/ (CC BY)
- [V] Juzek & Ward, "Why Does ChatGPT 'Delve' So Much?", COLING 2025 — https://aclanthology.org/2025.coling-main.426/ (CC BY)
- [V] "Word Overuse and Alignment in Large Language Models" — https://arxiv.org/abs/2508.01930
- [V] Reuters Institute: AI prose divergence (cites Yakura/MPI delve spike in human podcasts post-ChatGPT) — https://reutersinstitute.politics.ox.ac.uk/news/how-ai-generated-prose-diverges-human-writing-and-why-it-matters
- [V] OpenAI post-mortem on GPT-4o sycophancy (Apr 25 2025 rollback) — https://openai.com/index/expanding-on-sycophancy/
- [V] Anti-slop skills (MIT-licensed, patterns paraphrased): petergyang/no-ai-slop — https://github.com/petergyang/no-ai-slop ; hardikpandya/stop-slop — https://github.com/hardikpandya/stop-slop ; Speedrunlab/no-slop-writing — https://github.com/Speedrunlab/no-slop-writing ; curated list (CC0) — https://github.com/zhuyansen/awesome-humanizer-skills
- [U] Data-mined writing tells — https://github.com/JCarterJohnson/vibecoded-design-tells
- [V] Federal Plain Language Guidelines (public domain) — https://www.plainlanguage.gov/guidelines/
- [V] College Board survey on GenAI essays — https://research.collegeboard.org/media/pdf/ai-research-brief-1_vf.pdf ; RSC Education — https://edu.rsc.org/feature/comparing-ai-generated-and-students-work/4022187.article
- [U] Em-dash frequency rise in LLM prose — https://arxiv.org/abs/2606.29540
- [V] Inverted pyramid / BLUF — most important information first, used by journalists and required in US federal writing — https://en.wikipedia.org/wiki/Inverted_pyramid_(journalism) ; https://www.plainlanguage.gov/guidelines/
- [V] Minto, B., The Pyramid Principle (McKinsey, 1966; 2nd ed. 1998) — answer-first, mutually exclusive collectively exhaustive structure for business/scientific communication — https://en.wikipedia.org/wiki/The_Pyramid_Principle
- [V] Sollaci & Pereira, "The introduction, methods, results, and discussion (IMRAD) structure of a research article", Acta Cir Bras 2004 — abstract and intro state the main finding; results carry the data — https://pmc.ncbi.nlm.nih.gov/articles/PMC1409774/
