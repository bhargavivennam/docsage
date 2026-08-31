"""
DocSage · Phase 1 · Exercise 1 — Vectors from scratch
=====================================================

Every search engine, every embedding model, every "similar documents" feature
comes down to the four functions you are about to write. In Phase 3 you'll rank
15,000 Electron doc-chunks for a query; the ranking is literally
`rank_by_similarity(cosine_similarity)` — the thing you build right here.

Rules
-----
* Pure Python only: no NumPy, no imports beyond what's already at the top.
* Fill in each function marked TODO, then check yourself:

      python phases/01_foundations/exercise_1_vectors.py

* Don't move on until every check passes AND you can explain each function
  out loud in one sentence. (Claude will quiz you. Lovingly.)
"""

import math
import re
import sys

# ---------------------------------------------------------------------------
# Provided helper — not a learning target. Splits text into lowercase words.
#   tokenize("Sign the App!") -> ["sign", "the", "app"]
# ---------------------------------------------------------------------------
def tokenize(text):
    return re.findall(r"[a-z0-9]+", text.lower())


# ---------------------------------------------------------------------------
# 1. Dot product
#    Multiply the vectors element by element and sum the results.
#    dot([1, 2, 3], [4, 5, 6]) -> 1*4 + 2*5 + 3*6 = 32
#    Meaning: "how much do these two vectors point the same way?" (unscaled)
# ---------------------------------------------------------------------------
def dot(a, b):
    raise NotImplementedError("TODO: implement dot(a, b)")


# ---------------------------------------------------------------------------
# 2. Norm (vector length)
#    The Euclidean length: square root of the sum of squared components.
#    norm([3, 4]) -> 5.0
#    Hint: you already wrote most of this. What is dot(a, a)?
# ---------------------------------------------------------------------------
def norm(a):
    raise NotImplementedError("TODO: implement norm(a)")


# ---------------------------------------------------------------------------
# 3. Cosine similarity
#    dot(a, b) divided by (norm(a) * norm(b)).
#    Result is in [-1, 1]:  1 = same direction, 0 = unrelated, -1 = opposite.
#    Why divide by the norms? So a LONG document about cats and a SHORT
#    document about cats still count as similar — direction matters, not size.
#    Edge case: if either vector has norm 0 (e.g. an empty document),
#    return 0.0 instead of dividing by zero.
# ---------------------------------------------------------------------------
def cosine_similarity(a, b):
    raise NotImplementedError("TODO: implement cosine_similarity(a, b)")


# ---------------------------------------------------------------------------
# 4. Rank by similarity
#    Given one query vector and a list of candidate vectors, return the
#    candidate INDICES sorted from most similar to least similar (by cosine).
#    rank_by_similarity([1,1,0], [[1,0,0], [0,0,5], [2,2,0], [-1,-1,0]])
#      -> [2, 0, 1, 3]
#    Hint: enumerate + sorted with a key function.
# ---------------------------------------------------------------------------
def rank_by_similarity(query_vec, candidate_vecs):
    raise NotImplementedError("TODO: implement rank_by_similarity(...)")


# ---------------------------------------------------------------------------
# 5. Bag of words
#    Turn text into a vector of word counts, using a fixed vocabulary.
#    `vocab` maps word -> position, e.g. {"the": 0, "cache": 1, "invalidates": 2}
#    bag_of_words("The cache invalidates the cache.", vocab) -> [2, 2, 1]
#    Words that aren't in the vocabulary are simply ignored.
#    Use tokenize() (provided above) to split the text.
#    This is the simplest possible "text embedding" — Week 3's neural
#    embeddings are a smarter version of exactly this idea.
# ---------------------------------------------------------------------------
def bag_of_words(text, vocab):
    raise NotImplementedError("TODO: implement bag_of_words(text, vocab)")


# ===========================================================================
# Checks — run this file. Do not edit below this line.
# ===========================================================================

def _check_dot():
    assert dot([1, 2, 3], [4, 5, 6]) == 32, "dot([1,2,3],[4,5,6]) should be 32"
    assert dot([1, 0], [0, 1]) == 0, "perpendicular vectors have dot 0"
    assert dot([2], [-3]) == -6, "dot([2],[-3]) should be -6"

def _check_norm():
    assert abs(norm([3, 4]) - 5.0) < 1e-9, "norm([3,4]) should be 5.0"
    assert abs(norm([1, 1]) - math.sqrt(2)) < 1e-9, "norm([1,1]) should be sqrt(2)"
    assert norm([0, 0, 0]) == 0, "norm of the zero vector is 0"

def _check_cosine():
    assert abs(cosine_similarity([1, 2], [2, 4]) - 1.0) < 1e-9, \
        "[1,2] and [2,4] point the same way -> 1.0"
    assert abs(cosine_similarity([1, 0], [0, 1]) - 0.0) < 1e-9, \
        "perpendicular vectors -> 0.0"
    assert abs(cosine_similarity([1, 1], [1, 0]) - 0.70710678) < 1e-6, \
        "45 degrees apart -> ~0.707"
    assert abs(cosine_similarity([1, 1], [-1, -1]) - (-1.0)) < 1e-9, \
        "opposite directions -> -1.0"
    assert cosine_similarity([0, 0], [1, 2]) == 0.0, \
        "zero vector: return 0.0, don't divide by zero"

def _check_rank():
    got = rank_by_similarity([1, 1, 0], [[1, 0, 0], [0, 0, 5], [2, 2, 0], [-1, -1, 0]])
    assert list(got) == [2, 0, 1, 3], \
        f"expected [2, 0, 1, 3] (parallel > 45deg > perpendicular > opposite), got {got}"

def _check_bow():
    vocab = {"the": 0, "cache": 1, "invalidates": 2}
    assert bag_of_words("The cache invalidates the cache.", vocab) == [2, 2, 1]
    assert bag_of_words("warm the cache please", vocab) == [1, 1, 0], \
        "words missing from the vocab ('warm', 'please') are ignored"
    assert bag_of_words("", vocab) == [0, 0, 0], "empty text -> all zeros"

CHECKS = [
    ("dot product", _check_dot),
    ("norm", _check_norm),
    ("cosine similarity", _check_cosine),
    ("rank by similarity", _check_rank),
    ("bag of words", _check_bow),
]

# --- your first search engine (runs once all checks pass) ------------------
TINY_DOCS = [
    "open a browser window when the app is ready",
    "sign and notarize the app before you publish the app",
    "store the user password in the system keychain",
    "send a message from the renderer to the main process",
    "the tray icon shows a menu when clicked",
    "auto update downloads the new release in the background",
]

def _demo():
    vocab = {w: i for i, w in enumerate(sorted({t for d in TINY_DOCS for t in tokenize(d)}))}
    doc_vecs = [bag_of_words(d, vocab) for d in TINY_DOCS]
    query = "sign and notarize the app"
    ranked = rank_by_similarity(bag_of_words(query, vocab), doc_vecs)
    print(f'\n  Query: "{query}"')
    for rank, idx in enumerate(ranked[:3], start=1):
        print(f'   {rank}. doc {idx}: "{TINY_DOCS[idx]}"')
    assert ranked[0] == 1, "the signing doc should rank first"
    print("\n  That's a working search engine. Six documents today — 15,000 chunks in Phase 3.")

def main():
    print("DocSage · Exercise 1 — Vectors from scratch\n")
    todo, failed = [], []
    for name, check in CHECKS:
        try:
            check()
            print(f"  PASS  {name}")
        except NotImplementedError:
            print(f"  TODO  {name}")
            todo.append(name)
        except AssertionError as e:
            print(f"  FAIL  {name}\n        {e}")
            failed.append(name)
    print()
    if todo:
        print(f"  {len(todo)} function(s) left to write: {', '.join(todo)}")
    if failed:
        print(f"  {len(failed)} check(s) failing — read the message, then re-run.")
    if not todo and not failed:
        print("  All checks pass. Bonus demo:")
        _demo()
        print("\n  Done! Commit this, then open exercise_2_tfidf_search.py")
        return 0
    return 1

if __name__ == "__main__":
    sys.exit(main())
