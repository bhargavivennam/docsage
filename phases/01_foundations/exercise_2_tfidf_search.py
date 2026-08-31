"""
DocSage · Phase 1 · Exercise 2 — A real search engine in ~20 lines
==================================================================

In Exercise 1 your bag-of-words search had a flaw: the word "the" counted just
as much as the word "notarize". TF-IDF fixes that — words that appear in every
document get down-weighted, rare informative words get boosted.

This time you may use scikit-learn (this is the build-then-use pattern: you
built raw counts by hand, now you use the industrial version — knowingly).

Your job
--------
Implement `build_index` and `search` below, then run:

    python phases/01_foundations/exercise_2_tfidf_search.py

Docs you'll want open:
  * sklearn.feature_extraction.text.TfidfVectorizer  (fit_transform / transform)
  * sklearn.metrics.pairwise.cosine_similarity

Before you start, say out loud what TF and IDF each stand for and what the
product of the two rewards. If you can't — read the TfidfVectorizer user-guide
page first, it's short.
"""

import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# A miniature Electron knowledge base. In Phase 3, these ten snippets become
# ~15,000 chunks fetched from the real docs and issue tracker.
CORPUS = [
    "macOS refuses to open unsigned apps. Sign your app with a Developer ID "
    "certificate, enable the hardened runtime, and notarize the build so "
    "Gatekeeper will trust it.",

    "Use the safeStorage API to encrypt secrets before writing them to disk. "
    "The encryption key lives in the operating system keychain, so other apps "
    "cannot decrypt your data.",

    "The renderer talks to the main process over IPC. Expose a narrow bridge "
    "with contextBridge in a preload script and send messages with "
    "ipcRenderer.invoke.",

    "If a window shows a blank white screen, the renderer probably crashed or "
    "the URL failed to load. Check webContents crash events and the devtools "
    "console for errors.",

    "The autoUpdater checks a release feed, downloads the update in the "
    "background, and installs it on quit. Point it at your update server or "
    "GitHub releases.",

    "electron-builder packages your source into a distributable dmg or zip. "
    "The app files are bundled into an asar archive inside the final artifact.",

    "A Tray puts an icon in the macOS menu bar. Attach a context menu to the "
    "tray icon so users can reach common actions quickly.",

    "globalShortcut registers a keyboard accelerator that works even when the "
    "app has no focus. Unregister the shortcuts when the app quits.",

    "Call setAlwaysOnTop to pin a window above other windows. The always-on-top "
    "flag keeps a floating note visible over every other app.",

    "Show a native Notification to alert the user. On macOS you can also set a "
    "badge count on the dock icon.",
]


def build_index(corpus):
    """Fit a TfidfVectorizer on the corpus.

    Returns (vectorizer, doc_matrix) where doc_matrix has one row per document.
    Aim for 2 lines.
    """
    raise NotImplementedError("TODO: implement build_index")


def search(query, vectorizer, doc_matrix, k=3):
    """Return the top-k documents for the query as a list of (index, score)
    tuples, sorted by score descending.

    Steps: turn the query into a vector with the SAME vectorizer (transform,
    not fit_transform — why? put your answer in REFLECTIONS below), compute
    cosine similarity against every document row, take the top k.
    """
    raise NotImplementedError("TODO: implement search")


# ===========================================================================
# Checks — run this file. Do not edit below this line.
# ===========================================================================

TEST_QUERIES = [
    ("how do I notarize and sign my app for gatekeeper", 0),
    ("encrypt a saved password using the operating system keychain", 1),
    ("pin the note window above other apps", 8),
]

def main():
    print("DocSage · Exercise 2 — TF-IDF search\n")
    try:
        vectorizer, doc_matrix = build_index(CORPUS)
    except NotImplementedError:
        print("  TODO  build_index is not implemented yet")
        return 1

    n_rows = doc_matrix.shape[0]
    if n_rows != len(CORPUS):
        print(f"  FAIL  doc_matrix should have {len(CORPUS)} rows, has {n_rows}")
        return 1
    print(f"  PASS  index built: {n_rows} docs x {doc_matrix.shape[1]} terms")

    ok = True
    for query, expected_idx in TEST_QUERIES:
        try:
            results = search(query, vectorizer, doc_matrix, k=3)
        except NotImplementedError:
            print("  TODO  search is not implemented yet")
            return 1
        if len(results) != 3:
            print(f"  FAIL  expected 3 results, got {len(results)}")
            ok = False
            continue
        scores = [s for _, s in results]
        if scores != sorted(scores, reverse=True):
            print(f"  FAIL  results are not sorted by score: {scores}")
            ok = False
            continue
        top_idx, top_score = results[0]
        if top_idx == expected_idx:
            print(f'  PASS  "{query[:48]}..." -> doc {top_idx} ({top_score:.3f})')
        else:
            print(f'  FAIL  "{query[:48]}..." -> doc {top_idx}, expected {expected_idx}')
            print(f'        got:      "{CORPUS[top_idx][:70]}..."')
            print(f'        expected: "{CORPUS[expected_idx][:70]}..."')
            ok = False

    if ok:
        print("\n  All checks pass. Try your own queries below, then answer REFLECTIONS.")
        for q in ["my window is stuck blank", "update the app automatically"]:
            top = search(q, vectorizer, doc_matrix, k=1)[0]
            print(f'   "{q}" -> doc {top[0]} ({top[1]:.3f})')
        return 0
    return 1


# REFLECTIONS — answer in a short comment block here before committing:
#
# 1. Why must the query use vectorizer.transform() and never fit_transform()?
# 2. Run a query for "keychain password". Now try "credential storage".
#    The second one fails. This exact failure is WHY embeddings exist —
#    what is the name of this limitation? (Hint: exact ____ matching.)
# 3. Look at vectorizer.get_feature_names_out(). What happened to
#    "setAlwaysOnTop"? What does that tell you about tokenization choices?

if __name__ == "__main__":
    sys.exit(main())
