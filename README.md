# ask-the-manual

[![tests](https://github.com/jovemassana/ask-the-manual/actions/workflows/tests.yml/badge.svg)](https://github.com/jovemassana/ask-the-manual/actions/workflows/tests.yml)

**Do you need a vector database to chat with your documents? We asked 24 machine manuals 150 questions to find out.**

You want an AI that answers from your own documents. Most guides start with a vector database: a search that compares meaning instead of words. Two simpler ways exist. Let the AI read everything, or search for plain words.

With 24 manuals (about 38,000 words), this is what we got:

- **A bigger AI that read all the manuals every time got 102 of 102 right.** With the vector search it got 78, with plain word search 58.
- **It has a price.** Reading everything costs about 1 cent per question while the AI service remembers the manuals, and 17 cents when it does not. With a search it is half a cent.
- **With a small, cheap AI, reading everything was not clearly better:** 79 right, against 75 with the vector search. In 4 of 48 questions that the machine's manual does not answer, it answered anyway, against 1.
- **Plain word search is perfect until people use their own words.** It got 48 of 48 when the question used the words of the manual, and 10 of 54 when the question described the part ("the optic eye" for the print mark sensor).

![Right answers of 102. Read the whole library: bigger AI 102, small AI 79. Vector search: bigger AI 78, small AI 75. Plain word search: 58 with both](result.svg)

So, for a small library: try the bigger AI without any search first. If you need a search, because the library is too big or the questions are too many, use what you already know. Every question here names its machine. Looking only in the manual of that machine put the right section among the first ten in 102 of 102 questions, with the vector search. Without that it was 89.

## Look at it in one minute

You need Python 3 (tested with 3.12 and 3.14 on Windows and Ubuntu). Nothing to install, no account: all answers are saved here.

```
python mark.py table
python mark.py show word-search
python mark.py pages
```

The first prints the numbers of the tables below. The second shows every question that word search got wrong with the small AI. The third counts how often each search finds the right section.

## What we measured

23 December 2026. The factory, its machines and its manuals are invented. Of the 150 questions, 102 have an answer in the manuals and 48 do not. The first 90 (60 + 30) tested the three ways in the table, the other 60 (42 + 18) tested them again together with two repairs.

| How the AI gets its pages | AI | Right, of 102 | Manual's words, of 48 | Own words, of 54 | Answered anyway, of 48 | Dollars per 1000 questions |
|---|---|---|---|---|---|---|
| Whole library | small | 79 | 39 | 40 | 4 | 0.98 remembered, 8.34 not |
| Whole library | bigger | **102** | 48 | 54 | 0 | 10.32 remembered, 165.72 not |
| Word search | small | 58 | 48 | 10 | 0 | 0.31 |
| Word search | bigger | 58 | 48 | 10 | 0 | 5.39 |
| Vector search | small | 75 | 40 | 35 | 1 | 0.32 |
| Vector search | bigger | 78 | 42 | 36 | 0 | 5.48 |

- **Small** is Claude Haiku 5.5, **bigger** is Claude Sonnet 5.5. Each question ran once.
- **Whole library**: all 24 manuals go in with every question, about 82,000 tokens. The two searches hand over the five best sections of 265, about 1,600 tokens.
- **Answered anyway**: 48 questions have no answer in the manual of that machine. The right reply is "the manual does not say". Several wrong replies here were values of another machine.
- **Dollars**: the tokens of our runs at [list price](https://platform.claude.com/docs/en/about-claude/pricing). "Remembered" means that the service still has the library from an earlier question, which then costs a twentieth for the bigger AI and a tenth for the small one. Storing it for an hour costs 33 cents with the bigger AI and 2 with the small one.
- Without any manual the small AI guessed 7 of the first 60 right. So it did not know the answers beforehand. We did not try this with the bigger one.

What we learned:

1. **With the bigger AI, the search made the mistakes.** Whenever the vector search handed over the right section, it answered right, except once. In 23 of 102 questions the right section was not among the five. The small AI also missed 23 of 102 with the whole library in front of it.
2. **Five sections are few, and 24 manuals are many.** The vector search had the right section among its first five in 79 of 102 questions, and among the first 20 in 95. Looking only in the right manual: 91 among the first five, all 102 among the first ten. We saw this after the runs and only counted the sections. We did not test the answers.
3. **Two popular repairs did not beat the vector search here.** See below.

### Two repairs that we tried

After the first 60 questions we had two ideas. Testing them on the same questions would be cheating, so we asked for new ones. On those 42:

| | Small AI | Bigger AI |
|---|---|---|
| Whole library | 35 | 42 |
| Vector search | 32 | 32 |
| The AI first rewrites the question in manual words, then word search | 29 | 31 |
| Word search and vector search mixed into one list | 24 | 25 |
| Word search | 21 | 21 |

Rewriting helps word search a lot, but it does not pass the vector search. Mixing was worse than vectors alone: the word search was so often wrong that it pushed good sections off the list. We mixed them in the simplest way, with equal weight.

### What we expected

We wrote our guesses down before the runs. For the small AI, of 60: whole library 55, word search 46, vector search 50. It was 44, 37 and 43. For the repairs, of 42: mixing 33 and rewriting 34. It was 24 and 29. We expected too much of everything.

We also wrote down a rule for the verdict, and it was a bad one: it could say "you need vectors" and "you do not" at the same time. That is why this page shows the numbers and no single verdict.

### How we checked

- Different AIs did the different jobs. Fresh chats of Claude Opus wrote the manuals. Gemini 4, from another company, wrote the questions and answers from the manuals, without knowing how we would search. The two requests are in [question_request.txt](question_request.txt) and [new_question_request.txt](new_question_request.txt).
- A program checked that every answer stands word for word in the section it names. A fresh Claude chat then answered all 150 questions without the key, with only the right manual open. It agreed on 148. In the other two it named the same oil and added the amount.
- Programs and questions were frozen before the first run. After it we changed how the results are counted and added the two repairs. The three ways above stayed the same.
- A program marks the answers, and it is strict: "ISO VG 220, 1.4 L" fails when the key says "ISO VG 220". So a second reader, Claude Opus 5.5, marked every value that was given, without knowing which way or which AI gave it. The tables use its marks. `python mark.py report` shows both: for one way and one AI they differ by 3 answers at most. Claude also gave the answers, so Gemini marked the 175 different ones again, just as blind. It gave the same mark every time (`gemini_reader.json` in each folder of [runs](runs)).
- One reply could not be read and counts as wrong: the small AI wrote 10 A and then corrected itself to the right 56 A.
- Another AI recounted this page from the saved answers before we published it. It found the counts right and eleven things we had described badly, the costs above all. They are repaired.

## Limits

- The manuals are short, clean and written by AI. Real ones have scans, tables, old versions and contradictions. Expect lower numbers.
- The library fits into one message. With ten times more pages it would not fit, or cost far more, and you would need a search.
- The word search is the plain formula. It does not know that "bolts" and "bolt" are the same word. Repairing that would help it a little.
- Half of the questions avoid the words of the manual on purpose, and an AI wrote them, not a mechanic. If your people use the exact names, word search does much better than here.
- We tested one small search model ([bge-small-en-v1.5](https://huggingface.co/BAAI/bge-small-en-v1.5)). A bigger one may find more.
- One run per question. Do not read anything into differences of a few answers.
- Claude wrote the manuals and Claude answered the questions. Another company's AI may do better or worse. No person outside has checked this test yet.

## Try it yourself

This part needs [Claude Code](https://code.claude.com/docs/en/overview) and an account.

```
python ask.py "How tight do the cover bolts of Compressor 1 go?" --way whole-library --model sonnet
```

Your own documents: put them as `.md` files in `library`, with the name on the first line and `## ` before each section. Word search and the whole library work at once. For the vector search, install `numpy`, `onnxruntime` and `tokenizers`, and put two files of the search model into a folder `model`: `tokenizer.json`, and `model.onnx` from its folder `onnx`. Then delete `vectors.json` and run `python -c "import search; search.save_vectors([])"`.

| File | What it is |
|---|---|
| [library](library) | the 24 invented manuals |
| [questions.jsonl](questions.jsonl), [new_questions.jsonl](new_questions.jsonl) | the 90 first and the 60 new questions, with answer and proof |
| [search.py](search.py) | the searches, in plain Python |
| [ask.py](ask.py) | asks the AI one question |
| [mark.py](mark.py), [second_reader.py](second_reader.py) | mark and count |
| [runs](runs) | every answer, with its cost |

MIT licence.
