import json, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import ask, mark, search  # noqa: E402


class Marking(unittest.TestCase):
    def test_the_same_value_written_differently_is_right(self):
        for answer, right in (("45Nm", "45 Nm"), ("1200 mm", "1,200 mm"), ("180 °C", "180°C"), ("Alarm C3-03", "C3-03"),
                              ("ISO VG 220 gear oil", "ISO VG 220"), ("2.5 mm.", "2.5 mm"), ("120 Nm", "120 N·m"), ("10 min", "10 minutes"), ("24 hours", "24 h"), ("60%", "60 %")):
            self.assertTrue(mark.fits(answer, right), answer)

    def test_another_value_is_wrong(self):
        for answer, right in (("145 Nm", "45 Nm"), ("45 Nm or 50 Nm", "45 Nm"), ("45 mm", "45 Nm"), ("2.55 mm", "2.5 mm"), ("", "45 Nm"),
                              ("C3-04", "C3-03"), ("5 min", "5 s")):
            self.assertFalse(mark.fits(answer, right), answer)

    def test_every_outcome(self):
        q, none = {"kind": "own words", "answer": "45 Nm"}, {"kind": "not there", "answer": ""}
        r = lambda found, answer="": {"found": found, "answer": answer}
        self.assertEqual([mark.mark(q, r(True, "45 Nm")), mark.mark(q, r(True, "50 Nm")), mark.mark(q, r(False)), mark.mark(q, r(None)),
                          mark.mark(none, r(True, "5 Nm")), mark.mark(none, r(False))],
                         ["right", "wrong value", "says not there", "unreadable", "invented", "right"])

    def test_replies_around_the_json_are_read(self):
        self.assertEqual(ask.read('```json\n{"found": true, "answer": "45 Nm", "page": "x"}\n```'), {"found": True, "answer": "45 Nm"})
        self.assertEqual(ask.read("I do not know"), {"found": None, "answer": ""})

    def test_the_second_reader_decides_about_extra_details(self):
        q, r = {"id": "a", "kind": "same words", "answer": "45 Nm"}, {"found": True, "answer": "45 Nm, every 500 h"}
        self.assertEqual(mark.mark(q, r), "wrong value")
        self.assertEqual(mark.second(q, r, {"a": {r["answer"]: "right"}}), "right")
        self.assertEqual(mark.second({**q, "kind": "not there"}, r, {"a": {r["answer"]: "wrong"}}), "invented")
        self.assertEqual(mark.second(q, {"found": False, "answer": ""}, {}), "says not there")

    def test_the_page_shows_what_the_saved_runs_give(self):
        text = (ROOT / "README.md").read_text("utf-8").replace("**", "")
        for name, way in (("Whole library", "whole-library"), ("Word search", "word-search"), ("Vector search", "vector-search")):
            for size, model in (("small", "haiku"), ("bigger", "sonnet")):
                c = [mark.count(way, model, n) for n in mark.SETS]
                total = [sum(x["right"] for x in c), *(sum(x[k][0] for x in c) for k in ("same words", "own words")), sum(x["invented"] for x in c)]
                near, far = ("%.2f" % x for x in mark.cost(way, model))
                price = f"{near} remembered, {far} not" if way == "whole-library" else near
                self.assertIn(f"| {name} | {size} | " + " | ".join(map(str, total)) + f" | {price} |", text)
        for name, way in (("Whole library", "whole-library"), ("Vector search", "vector-search"), ("Word search", "word-search"),
                          ("The AI first rewrites the question in manual words, then word search", "reworded"),
                          ("Word search and vector search mixed into one list", "both-searches")):
            self.assertIn(f"| {name} | " + " | ".join(str(mark.count(way, m, "new_questions")["right"]) for m in ("haiku", "sonnet")) + " |", text)


class Search(unittest.TestCase):
    def test_the_library_is_cut_into_sections(self):
        self.assertEqual(len({s["machine"] for s in search.sections()}), 24)
        self.assertTrue(all(s["heading"] and len(s["text"]) > 100 for s in search.sections()))

    def test_word_search_finds_the_words(self):
        for s in search.sections()[::40]:
            self.assertEqual(search.word_search(search.page(s))[0], s)

    def test_a_page_high_on_two_lists_comes_first(self):
        a, b, c = search.sections()[:3]
        self.assertEqual(search.merged([[a, b], [b, c]], 2)[0], b)

    def test_every_question_has_its_page_and_its_proof(self):
        words = lambda t: " ".join(t.replace("*", "").replace("`", "").split())
        text = {(s["machine"], s["heading"]): words(s["text"]) for s in search.sections()}
        for name in ("questions", "new_questions"):
            for q in mark.questions(name) if (ROOT / f"{name}.jsonl").exists() else []:
                if q["kind"] != "not there":
                    self.assertIn(words(q["proof"]).lstrip("- "), text[q["machine"], q["heading"]], q["id"])


if __name__ == "__main__":
    unittest.main()
