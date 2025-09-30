#!/usr/bin/env python3
"""
translate_dict.py
Simple offline dictionary-based translator (English -> Sesotho).

 - Added normalize_text() so keys and user input are processed the same way.
 - Normalization lowercases, strips, removes punctuation, collapses spaces.
"""

# --- IMPORTS ---
import csv
import time
import os
import re       # regular expressions for normalization
import unicodedata  # helps normalize Unicode text (optional)

# --- NORMALIZATION ---
def normalize_text(s: str) -> str:
    """
    Normalize text for consistent lookup:
     - convert to Unicode NFC form (makes composed characters consistent)
     - strip leading/trailing whitespace
     - lowercase
     - remove punctuation characters (keeps letters and numbers)
     - collapse multiple spaces to a single space

    """
    if s is None:
        return ""
    # Unicode normalize (recommended for multilingual text)
    s = unicodedata.normalize('NFC', s)
    # strip and lowercase
    s = s.strip().lower()
    # remove punctuation: keep word characters and whitespace
    # NOTE: \w tries to match word characters; with UNICODE, it covers many scripts.
    s = re.sub(r'[^\w\s]', '', s, flags=re.UNICODE)
    # collapse repeated whitespace to a single space
    s = re.sub(r'\s+', ' ', s).strip()
    return s

# --- HELPER: load_dictionary ---
def load_dictionary(filename="dictionary1.csv"):
    """
    Read dictionary.csv and return a dict mapping normalized_english -> sesotho.
    Returns: (dictionary, load_time_seconds)
    """
    start = time.perf_counter()
    d = {}
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Cannot find {filename}. Save the CSV in the same folder.")
    with open(filename, newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        header = next(reader, None)   # skip header if present
        for row in reader:
            if len(row) < 2:
                continue
            eng_raw = row[0].strip()
            ses_raw = row[1].strip()
            # normalize the key so CSV entries and user input match same rules
            eng = normalize_text(eng_raw)
            ses = ses_raw  # keep translation text as-is (display form)
            if eng:
                d[eng] = ses
    elapsed = time.perf_counter() - start
    return d, elapsed

# --- HELPER: simple_word_by_word ---
def simple_word_by_word(phrase, dictionary):
    """
    Fallback translator: translate each word independently using dictionary.
    Uses normalization on each token so punctuation and case don't break matches.
    Unknown words are shown as <word>.
    """
    # Normalize the phrase (removes punctuation and collapses spaces)
    norm_phrase = normalize_text(phrase)
    tokens = norm_phrase.split()  # split on whitespace into list of words
    out_tokens = []
    for t in tokens:
        key = t  # already normalized
        # try exact word match
        if key in dictionary:
            out_tokens.append(dictionary[key])
        else:
            # unknown -> keep original or mark <unk>
            out_tokens.append(f"<{t}>")
    return " ".join(out_tokens)

# --- MAIN INTERACTIVE LOOP ---
def main():
    print("Simple offline translator (English -> Sesotho) — dictionary-only (normalized)")
    try:
        dictionary, load_time = load_dictionary("dictionary1.csv")
    except FileNotFoundError as e:
        print(e)
        return

    print(f"Loaded dictionary with {len(dictionary)} entries in {load_time*1000:.1f} ms.")
    print("Type 'exit' to quit.")
    while True:
        phrase = input("\nEnter English phrase: ").strip()
        if not phrase:
            print("Please type something or 'exit'.")
            continue
        if normalize_text(phrase) == 'exit':
            print("Goodbye.")
            break

        # Normalize phrase for lookup
        key = normalize_text(phrase)

        # Measure lookup time
        t0 = time.perf_counter()
        # 1) try exact phrase match
        if key in dictionary:
            result = dictionary[key]
            lookup_kind = "exact phrase"
        else:
            # 2) fallback to word-by-word
            result = simple_word_by_word(key, dictionary)
            lookup_kind = "word-by-word"
        elapsed = (time.perf_counter() - t0) * 1000.0  # milliseconds

        # Output
        print(f"\nLookup method: {lookup_kind}")
        print(f"Translation: {result}")
        print(f"Lookup time: {elapsed:.3f} ms")

if __name__ == "__main__":
    main()
