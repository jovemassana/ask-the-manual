"""Ways to find the pages of the manuals that fit a question.

word_search   plain words, the BM25 formula from the 1990s. Nothing to install.
vector_search a small language model turns every section and the question into 384
              numbers; the sections with the closest numbers win. This is what a
              vector database does. With 24 manuals a list in memory is enough.
merged        one list made of several: a page high on many lists comes first
              (reciprocal rank fusion).
"""
import array, base64, json, math, re
from collections import Counter
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGES = 5  # sections handed to the AI. Fixed before the test.
MODEL = "bge-small-en-v1.5"


@lru_cache
def sections():
    """Every manual is cut at its '## ' headings: [{'machine', 'heading', 'text'}]."""
    out = []
    for file in sorted((HERE / "library").glob("*.md")):
        first, *parts = re.split(r"^## ", file.read_text("utf-8"), flags=re.M)
        machine = first.split("\n")[0].lstrip("# ").strip()
        for part in parts:
            heading, _, text = part.partition("\n")
            out.append({"machine": machine, "heading": heading.strip(), "text": text.strip()})
    return out


def page(s):
    return f"{s['machine']}, {s['heading']}\n{s['text']}"


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def word_search(question, pages=PAGES, k1=1.5, b=0.75):
    counts = [Counter(words(page(s))) for s in sections()]
    sizes = [sum(c.values()) for c in counts]
    mean = sum(sizes) / len(sizes)
    scores = [0.0] * len(counts)
    for w in set(words(question)):
        having = sum(w in c for c in counts)
        rare = math.log(1 + (len(counts) - having + 0.5) / (having + 0.5))
        for i, c in enumerate(counts):
            scores[i] += rare * c[w] * (k1 + 1) / (c[w] + k1 * (1 - b + b * sizes[i] / mean))
    return best(scores, pages)


def vector_search(question, pages=PAGES):
    saved = json.loads((HERE / "vectors.json").read_text("utf-8"))
    if question in saved["questions"]:
        q = unpack(saved["questions"][question])  # saved, so the test needs no model
    else:
        q = embed(["Represent this sentence for searching relevant passages: " + question])[0]
    scores = [sum(x * y for x, y in zip(q, unpack(v))) for v in saved["sections"]]
    return best(scores, pages)


def merged(lists, pages=PAGES):
    scores = [0.0] * len(sections())
    for found in lists:
        for place, s in enumerate(found, 1):
            scores[sections().index(s)] += 1 / (60 + place)
    return best(scores, pages)


def both_searches(question, pages=PAGES):
    return merged([word_search(question, 20), vector_search(question, 20)], pages)


def best(scores, pages):
    order = sorted(range(len(scores)), key=lambda i: (-scores[i], i))
    return [sections()[i] for i in order[:pages]]


def pack(vector):
    return base64.b64encode(array.array("f", vector).tobytes()).decode()


def unpack(text):
    return array.array("f", base64.b64decode(text))


def embed(texts):
    """Needs numpy, onnxruntime, tokenizers, and the model's two files in the folder 'model' (see README)."""
    import numpy as np, onnxruntime
    from tokenizers import Tokenizer
    tok = Tokenizer.from_file(str(HERE / "model" / "tokenizer.json"))
    tok.enable_truncation(512)
    tok.enable_padding()
    net = onnxruntime.InferenceSession(str(HERE / "model" / "model.onnx"), providers=["CPUExecutionProvider"])
    out = []
    for i in range(0, len(texts), 16):
        enc = tok.encode_batch(texts[i:i + 16])
        feed = {"input_ids": np.array([e.ids for e in enc]), "attention_mask": np.array([e.attention_mask for e in enc]),
                "token_type_ids": np.array([e.type_ids for e in enc])}
        first = net.run(None, {k.name: feed[k.name] for k in net.get_inputs()})[0][:, 0]
        out += [list(map(float, v / np.linalg.norm(v))) for v in first]
    return out


def save_vectors(questions):
    """Turn the library and these questions into numbers. Questions saved before are kept."""
    file = HERE / "vectors.json"
    data = json.loads(file.read_text("utf-8")) if file.exists() else {
        "model": MODEL, "sections": [pack(v) for v in embed([page(s) for s in sections()])], "questions": {}}
    new = [q for q in questions if q not in data["questions"]]
    data["questions"].update(zip(new, map(pack, embed(["Represent this sentence for searching relevant passages: " + q for q in new]))))
    file.write_text(json.dumps(data), "utf-8")
