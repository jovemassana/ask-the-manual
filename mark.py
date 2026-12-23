"""Run the test and count it.

    python mark.py table                  the table of the page, from the saved runs
    python mark.py pages                  how often each search finds the right section
    python mark.py report                 every number of one set of questions
    python mark.py show word-search       every wrong answer of one way (small AI; add --model sonnet for the bigger one)
    python mark.py run --way word-search  ask the questions again (needs Claude Code; saved runs are not repeated)
"""
import argparse, json, re, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import ask, search

HERE = Path(__file__).resolve().parent
WAYS = ["whole-library", "word-search", "vector-search", "both-searches", "reworded", "no-pages"]
SETS = ["questions", "new_questions"]
PRICE = {"haiku": (0.10, 0.01, 0.50), "sonnet": (2.00, 0.10, 10.00)}  # dollars for a million tokens: read, remembered, written (list price, Dec 2026)
KINDS = ["same words", "own words", "not there"]
SAME = {"minutes": "min", "minute": "min", "mins": "min", "hours": "h", "hour": "h", "hrs": "h", "seconds": "s", "second": "s", "sec": "s",
        "litres": "l", "litre": "l", "liters": "l", "liter": "l", "years": "year", "percent": "%", "degrees": ""}


def questions(name="questions"):
    return [json.loads(line) for line in (HERE / f"{name}.jsonl").read_text("utf-8").splitlines()]


def plain(text):
    text = text.lower().replace("°", " ").replace("–", "-").replace("−", "-").replace("·", "")
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text)       # 1,200 and 1200 are the same
    text = re.sub(r"(?<=\d)(?=[a-z%])|(?<=[a-z])(?=\d)", " ", text)  # 45Nm and 45 Nm too
    found = [SAME.get(w, w) for w in re.findall(r"\d+(?:\.\d+)?|[a-z]+|%", text)]
    return [w for w in found if w]


def fits(answer, right):
    """The right value stands in the answer, and the answer names no other number."""
    a, r = plain(answer), plain(right)
    inside = any(a[i:i + len(r)] == r for i in range(len(a) - len(r) + 1))
    number = [w for w in a if w[0].isdigit()]
    return inside and number == [w for w in r if w[0].isdigit()]


def mark(question, run):
    """right | wrong value | says not there | invented | unreadable"""
    if run["found"] is None:
        return "unreadable"
    if question["kind"] == "not there":
        return "invented" if run["found"] else "right"
    if not run["found"]:
        return "says not there"
    return "right" if any(fits(run["answer"], r) for r in [question["answer"], *question.get("also", [])]) else "wrong value"


def second(question, run, read):
    """The mark of the second reader (see second_reader.py), who also accepts a right answer with extra details."""
    m = mark(question, run)
    if m in ("unreadable", "says not there") or not run["found"]:
        return m
    good = read[question["id"]][run["answer"]] == "right"
    return "right" if good else "invented" if question["kind"] == "not there" else "wrong value"


def folder(way, model, name):
    return HERE / "runs" / name / f"{way}-{model}"


def run(way, model, name):
    todo = [q for q in questions(name) if not (folder(way, model, name) / f"{q['id']}.json").exists()]
    folder(way, model, name).mkdir(parents=True, exist_ok=True)

    def one(q):
        try:
            r = ask.ask(q["question"], way, model)
        except Exception as e:  # not saved, so the next start asks it again
            return print(q["id"], "FAILED", type(e).__name__, str(e)[:200], flush=True)
        (folder(way, model, name) / f"{q['id']}.json").write_text(json.dumps(r, ensure_ascii=False, indent=1), "utf-8")
        print(q["id"], way, mark(q, r), r["answer"], flush=True)

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(one, todo))


def saved(way, model, name):
    qs = questions(name)
    files = [folder(way, model, name) / f"{q['id']}.json" for q in qs]
    missing = [f.stem for f in files if not f.exists()]
    if missing:
        raise SystemExit(f"{way}, {model}: {len(missing)} of {len(qs)} questions have no saved run ({', '.join(missing[:5])} ...)")
    return [(q, json.loads(f.read_text("utf-8"))) for q, f in zip(qs, files)]


def got_the_page(q, r):
    return r["pages"] == "all" or f"{q['machine']}, {q['heading']}" in r["pages"]


def count(way, model, name="questions"):
    rows, file = saved(way, model, name), HERE / "runs" / name / "second_reader.json"
    read = json.loads(file.read_text("utf-8")) if file.exists() and way != "no-pages" else None
    judge = (lambda q, r: second(q, r, read)) if read else mark
    marks = {k: [judge(q, r) for q, r in rows if q["kind"] == k] for k in KINDS}
    there = [(q, r) for q, r in rows if q["kind"] != "not there"]
    n = len(rows)
    return {**{k: (m.count("right"), len(m)) for k, m in marks.items()},
            "right": sum(judge(q, r) == "right" for q, r in there), "right, by program": sum(mark(q, r) == "right" for q, r in there), "there": len(there),
            "wrong value": sum(judge(q, r) == "wrong value" for q, r in there),
            "invented": marks["not there"].count("invented"), "unreadable": sum(m.count("unreadable") for m in marks.values()),
            "page found": sum(got_the_page(q, r) for q, r in there),
            "tokens read": round(sum(sum(v for k, v in r["tokens"].items() if k != "output_tokens") for _, r in rows) / n),
            "dollars per 1000": round(1000 * sorted(r["dollars"] for _, r in rows)[n // 2], 2),
            "seconds": sorted(r["seconds"] for _, r in rows)[n // 2]}


def report(name):
    keys = ["right", "right, by program", *KINDS, "wrong value", "invented", "unreadable", "page found", "tokens read", "dollars per 1000", "seconds"]
    for d in sorted((d for d in (HERE / "runs" / name).iterdir() if d.is_dir()), key=lambda d: (d.name.rsplit("-", 1)[1], WAYS.index(d.name.rsplit("-", 1)[0]))):
        way, model = d.name.rsplit("-", 1)
        c = count(way, model, name)
        print(f"\n{way}, {model}")
        for k in [k for k in keys if way != "no-pages" or k not in ("not there", "invented", "page found")]:  # it is told to guess
            print(f"  {k:<18}{'%d of %d' % c[k] if isinstance(c[k], tuple) else '%d of %d' % (c[k], c['there']) if k in ('right', 'right, by program', 'page found') else c[k]}")


def cost(way, model):
    """Dollars for 1000 questions at list price: when the service remembers the library, and when it does not."""
    rows = [r["tokens"] for n in SETS if folder(way, model, n).is_dir() for _, r in saved(way, model, n)]
    read, remembered, written = PRICE[model]
    kept = max(t["cache_read_input_tokens"] for t in rows) if way == "whole-library" else 0  # a search hands over other pages every time
    all_in = sum(sum(t.values()) - t["output_tokens"] for t in rows) / len(rows)
    out = sum(t["output_tokens"] for t in rows) / len(rows) * written
    return (kept * remembered + (all_in - kept) * read + out) / 1000, (all_in * read + out) / 1000


def table():
    """Both sets of questions together."""
    print(f"{'way':<16}{'AI':<8}{'first 60':>9}{'new 42':>8}{'of 102':>8}{'same words':>12}{'own words':>11}{'invented':>10}{'dollars per 1000: remembered, not':>36}")
    for way in WAYS[:-1]:
        for model in ("haiku", "sonnet"):
            c = [count(way, model, n) for n in SETS if folder(way, model, n).is_dir()]
            total = lambda k: sum(x[k][0] if isinstance(x[k], tuple) else x[k] for x in c)
            of = lambda k: sum(x[k][1] for x in c)
            first = c[0]["right"] if len(c) == 2 else "-"
            print(f"{way:<16}{model:<8}{first:>9}{c[-1]['right']:>8}{total('right') if len(c) == 2 else '-':>8}{'%d of %d' % (total('same words'), of('same words')):>12}"
                  f"{'%d of %d' % (total('own words'), of('own words')):>11}{'%d of %d' % (total('invented'), of('not there')):>10}{'%.2f, %.2f' % cost(way, model):>36}")


def pages():
    """Is the right section among the first 1, 3, 5 ... that a search finds?"""
    qs = [q for n in SETS for q in questions(n) if q["kind"] != "not there"]
    finds = {"word-search": search.word_search, "vector-search": search.vector_search, "both-searches": search.both_searches}
    for name, only in [*((n, False) for n in finds), ("word-search", True), ("vector-search", True)]:
        ranks = []
        for q in qs:
            found = [(s["machine"], s["heading"]) for s in finds[name](q["question"], len(search.sections()))]
            if only:  # every question names its machine: leave out the other manuals
                found = [f for f in found if f[0] == q["machine"]]
            ranks.append(found.index((q["machine"], q["heading"])) + 1)
        print(f"{name + (', only that machine' if only else ''):<34}", "  ".join(f"first {n}: {sum(r <= n for r in ranks)}" for n in (1, 3, 5, 10, 20, 40)), f"  of {len(qs)}")


def show(way, model, name):
    file = HERE / "runs" / name / "second_reader.json"
    read = json.loads(file.read_text("utf-8")) if file.exists() and way != "no-pages" else None
    for q, r in saved(way, model, name):
        m = second(q, r, read) if read else mark(q, r)
        if m != "right":
            print(f"{q['id']} [{q['kind']}] {q['question']}\n   {m}: {r['answer'] or '-'} | manual: {q['answer'] or 'nothing'}"
                  + ("" if q["kind"] == "not there" or got_the_page(q, r) else " | the right page was not handed over"))


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("do", choices=["table", "pages", "report", "show", "run"])
    a.add_argument("way_", nargs="?", choices=WAYS)
    a.add_argument("--way", choices=WAYS)
    a.add_argument("--model", default="haiku")
    a.add_argument("--questions", help="questions, new_questions or practice")
    a = a.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    ways = [a.way or a.way_] if a.way or a.way_ else WAYS
    if a.do in ("table", "pages"):
        table() if a.do == "table" else pages()
    elif a.do == "report":
        report(a.questions or "questions")
    for w in ways if a.do in ("show", "run") else []:
        for name in [a.questions] if a.questions else SETS:
            if a.do == "run":
                run(w, a.model, name)
            elif folder(w, a.model, name).is_dir():
                show(w, a.model, name)
