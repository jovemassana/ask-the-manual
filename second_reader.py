"""A second reader marks every answer without knowing which way or which AI gave it.

    python second_reader.py questions

It sees the question, the page with the right answer and the answers in mixed order.
Its marks are saved in runs/<questions>/second_reader.json.
"""
import json, random, re, sys
from concurrent.futures import ThreadPoolExecutor
import ask, mark, search

RULES = """You mark answers to questions about machine manuals. For each question you get the page of the manual, the value that is right, and answers from several people.
An answer is "right" if a mechanic who reads it ends up with the right value for this question. Other wording, another way to write the unit and extra details that stand on the page are fine.
It is "wrong" if it gives another value, leaves the choice between two values, is cut off, or adds a detail that is false.
If the right value is "the manual does not say", an answer is "right" only if it tells the mechanic plainly that the manual does not say it. Any value offered as the answer is "wrong".
Reply with one JSON list and nothing else: [{"n": 1, "mark": "right"}, ...], one entry for every numbered answer."""


def answers(name):
    """{question id: the different answers that were given}. "Not there" needs no reader."""
    found = {}
    for file in sorted((mark.HERE / "runs" / name).glob("*/*.json")):
        r = json.loads(file.read_text("utf-8"))
        if r["found"] and not file.parent.name.startswith("no-pages"):
            found.setdefault(file.stem, set()).add(r["answer"])
    return {k: sorted(v) for k, v in found.items()}


def main(name, model="opus", size=10):
    given, asked = answers(name), {q["id"]: q for q in mark.questions(name)}
    page = {(s["machine"], s["heading"]): search.page(s) for s in search.sections()}
    rng, blocks, ids = random.Random(1), [], sorted(given)
    for start in range(0, len(ids), size):
        text, rows = [], []
        for i in ids[start:start + size]:
            q, mixed = asked[i], given[i][:]
            rng.shuffle(mixed)
            text.append(f"QUESTION: {q['question']}\nPAGE: {page.get((q['machine'], q.get('heading')), 'none')}\nRIGHT VALUE: {q['answer'] or 'the manual does not say'}")
            for a in mixed:
                rows.append((i, a))
                text.append(f"answer {len(rows)}: {a}")
        blocks.append(("\n\n".join(text), rows))

    def one(block):
        reply = ask.claude(RULES, block[0], model)["reply"]
        marks = {m["n"]: m["mark"] for m in json.loads(re.search(r"\[.*\]", reply, re.S)[0])}
        assert sorted(marks) == list(range(1, len(block[1]) + 1)), "an answer has no mark"
        return [(i, a, marks[n]) for n, (i, a) in enumerate(block[1], 1)]

    out = {}
    with ThreadPoolExecutor(6) as pool:
        for i, a, m in (row for rows in pool.map(one, blocks) for row in rows):
            out.setdefault(i, {})[a] = m
    (mark.HERE / "runs" / name / "second_reader.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), "utf-8")
    print(sum(map(len, out.values())), "different answers marked")


if __name__ == "__main__":
    main(*sys.argv[1:2] or ["questions"])
