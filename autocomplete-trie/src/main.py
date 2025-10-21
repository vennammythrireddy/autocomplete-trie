import argparse
from src.autocomplete import Autocomplete

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", type=str, default="data/words_small.txt")
    parser.add_argument("--memory", type=str, default="data/user_learned.txt")
    parser.add_argument("-k", type=int, default=5)
    args = parser.parse_args()

    ac = Autocomplete(args.corpus, args.memory)

    while True:
        prefix = input("\nEnter prefix (or :quit to exit): ").strip()
        if prefix == ":quit":
            break
        suggestions = ac.suggest(prefix, args.k)
        if suggestions:
            for w, f in suggestions:
                print(f"{w} (freq={f})")
        else:
            print("No suggestions found.")

if __name__ == "__main__":
    main()