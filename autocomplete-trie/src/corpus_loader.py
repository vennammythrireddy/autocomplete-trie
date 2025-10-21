def load_corpus_file(path):
    words = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                if "," in line:
                    w, fval = line.split(",", 1)
                    words.append((w.strip(), int(fval)))
                else:
                    words.append((line.strip(), 1))
    except FileNotFoundError:
        print(f"[WARN] Corpus file not found: {path}")
    return words