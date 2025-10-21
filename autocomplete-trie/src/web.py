# src/web.py
from __future__ import annotations
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from src.autocomplete import Autocomplete

# Resolve project root (…/autocomplete-trie)
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CORPUS = ROOT / "data" / "words_small.txt"
DEFAULT_MEMORY = ROOT / "data" / "user_learned.txt"

app = Flask(
    __name__,
    template_folder=str(ROOT / "templates"),
    static_folder=str(ROOT / "static"),
)

# Build autocomplete (loads corpus + memory)
ac = Autocomplete(str(DEFAULT_CORPUS), str(DEFAULT_MEMORY))

# --- Startup sanity logs ---
try:
    test = ac.suggest("he", 5)
    print("[BOOT] corpus:", DEFAULT_CORPUS)
    print("[BOOT] memory:", DEFAULT_MEMORY)
    print("[BOOT] example /api/suggest?prefix=he =>", test)
except Exception as e:
    print("[BOOT] ERROR while building autocomplete:", e)

@app.get("/")
def index():
    # Minimal page uses inline JS to avoid any static caching issues
    return render_template("index.html")

@app.get("/api/suggest")
def suggest():
    prefix = request.args.get("prefix", "", type=str)
    k = request.args.get("k", 5, type=int)
    results = ac.suggest((prefix or "").strip(), k)
    return jsonify([{"word": w, "freq": f} for (w, f) in results])

@app.post("/api/learn")
def learn():
    data = request.get_json(silent=True) or {}
    word = (data.get("word") or "").strip()
    weight = int(data.get("weight") or 5)
    if not word:
        return jsonify({"ok": False, "error": "word required"}), 400
    ac.learn(word, weight)
    return jsonify({"ok": True, "word": word, "weight": weight})

if __name__ == "__main__":
    # IMPORTANT: run from the project root:
    #    python -m src.web
    app.run(host="127.0.0.1", port=5000, debug=True)