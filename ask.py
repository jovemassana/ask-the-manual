"""Ask the manuals one question.

    python ask.py "What is the belt tension of Conveyor 3?" --way word-search

Needs Claude Code (the `claude` command) with an account. The saved test in runs/
needs neither: see mark.py.
"""
import argparse, json, re, subprocess, sys, tempfile, time
from pathlib import Path
import search

RULES = """You answer questions of mechanics in a biscuit factory. Below are pages from the manuals of its machines.
Use only these pages. Never use the value of another machine and never use general knowledge.
Reply with one line of JSON and nothing else.
If the pages give the answer for the machine in the question: {"found": true, "answer": "<only the value, as the manual writes it>", "page": "<machine, heading>"}
If they do not: {"found": false}"""
GUESS = """You answer questions of mechanics in a biscuit factory. You have no manual. Give your best guess, always.
Reply with one line of JSON and nothing else: {"found": true, "answer": "<only the value>", "page": ""}"""

REWORD = """A mechanic in a biscuit factory asks a question. The answer stands in a machine manual, but the manual may use other words.
Write three short searches with the words that a manual would use for the same thing. Name the machine in each.
Reply with one line of JSON and nothing else: ["...", "...", "..."]"""


def pages_for(way, question):
    if way == "whole-library":
        return search.sections()
    return {"word-search": search.word_search, "vector-search": search.vector_search, "both-searches": search.both_searches}[way](question)


def claude(system, message, model, timeout=240):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:  # an empty folder: the AI sees this text, nothing else
        file = Path(tmp) / "system.txt"
        file.write_text(system, "utf-8")
        start = time.time()
        done = subprocess.run(["claude", "-p", "--model", model, "--setting-sources", "", "--strict-mcp-config", "--tools", "",
                               "--no-session-persistence", "--system-prompt-file", str(file), "--output-format", "json"],
                              input=message, capture_output=True, text=True, encoding="utf-8", cwd=tmp, timeout=timeout)
        seconds = round(time.time() - start, 1)
    out = json.loads(done.stdout)
    if out.get("is_error"):
        raise RuntimeError(out.get("result"))
    tokens = {k: out["usage"].get(k, 0) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")}
    return {"reply": out["result"], "model": next(iter(out["modelUsage"])), "seconds": seconds, "dollars": out["total_cost_usd"], "tokens": tokens}


def ask(question, way, model="haiku"):
    first = None
    if way == "no-pages":
        pages, system = [], GUESS
    else:
        if way == "reworded":  # one short extra question to the AI, then plain word search
            first = claude(REWORD, question, model)
            hit = re.search(r"\[.*\]", first["reply"], re.S)
            searches = [question] + [str(s) for s in (json.loads(hit[0]) if hit else [])][:3]
            pages = search.merged([search.word_search(s, 20) for s in searches])
        else:
            pages = pages_for(way, question)
        system = RULES + "\n\n" + "\n\n".join("### " + search.page(s) for s in pages)
    r = claude(system, question, model)
    if first:
        r["seconds"], r["dollars"] = round(r["seconds"] + first["seconds"], 1), r["dollars"] + first["dollars"]
        r["tokens"] = {k: v + first["tokens"][k] for k, v in r["tokens"].items()}
        r["searches"] = searches[1:]
    names = "all" if len(pages) > 20 else [f"{s['machine']}, {s['heading']}" for s in pages]
    return {**r, **read(r["reply"]), "pages": names}


def read(reply):
    """The JSON line of the AI. Anything else counts as an answer that cannot be read."""
    hit = re.search(r"\{.*\}", reply, re.S)
    try:
        data = json.loads(hit[0])
        return {"found": bool(data["found"]), "answer": str(data.get("answer") or "")}
    except (TypeError, ValueError, KeyError):
        return {"found": None, "answer": ""}


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("question")
    a.add_argument("--way", choices=["whole-library", "word-search", "vector-search", "both-searches", "reworded", "no-pages"], default="word-search")
    a.add_argument("--model", default="haiku")
    a = a.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    r = ask(a.question, a.way, a.model)
    print(r["answer"] if r["found"] else "The manual does not say." if r["found"] is False else r["reply"])
    print(f"\npages read: {r['pages'] if r['pages'] == 'all' else '; '.join(r['pages'])}\n{r['model']}, {r['seconds']} s, {r['dollars']:.4f} dollars")
