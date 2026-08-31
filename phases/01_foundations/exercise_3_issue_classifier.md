# Phase 1 · Exercise 3 — The issue-triage classifier (spec)

Your first end-to-end ML project on **real, messy data**: fetch ~2,000 closed issues from
Electron's GitHub repo and train a model that predicts whether an issue is a **bug** or
**not a bug** from its title and body. This is a genuinely useful task — big OSS projects
use exactly this kind of model to auto-triage incoming issues.

No scaffold this time — you write the files. That's deliberate. Claude reviews when you're done
(`review phase 1`), and unblocks you when you're stuck (hints first, answers second).

**Deliverables** (in `phases/01_foundations/`):

```
fetch_issues.py        downloads issues -> data/issues_raw.jsonl
train_classifier.py    trains, evaluates, saves confusion_matrix.png
findings.md            5 sentences on what the model gets wrong and why
```

---

## Part A — Fetch the data (`fetch_issues.py`)

Pull ~2,000 closed issues using the GitHub REST API with `requests`:

```
GET https://api.github.com/repos/electron/electron/issues?state=closed&per_page=100&page=N
```

20 pages × 100 = 2,000 items. Save one JSON object per line ("JSONL") to
`data/issues_raw.jsonl` with the fields you need: `number`, `title`, `body`, and the list of
label names. Print a running count so you can see progress. Be polite: `time.sleep(1)` between
pages.

**Gotchas you will hit (on purpose — this is the real-data part of the lesson):**

1. **The `/issues` endpoint also returns pull requests.** Every PR is an issue in GitHub's data
   model. Detect them (PR items have a `"pull_request"` key) and skip them — otherwise your
   "bug classifier" is secretly a "PR detector".
2. **`body` can be `None`.** Handle it or your text pipeline crashes on issue ~40.
3. **Rate limits.** Unauthenticated = 60 requests/hour — enough for 20 pages, but only barely
   if you re-run. Optional: send a `GITHUB_TOKEN` from `.env` as a
   `Authorization: Bearer <token>` header for 5,000/hour. (Check the
   `X-RateLimit-Remaining` response header and print it.)

## Part B — Build the labels

- Load the JSONL. Inspect label distribution first: `collections.Counter` over all label names.
  You'll see Electron's labels are messy — things like `bug :beetle:`.
- Target: `y = 1` if **any** label name contains the substring `"bug"`, else `0`.
- Keep only issues that have **at least one label** (unlabeled issues are unknowable, not negative).
- Feature text: `title + "\n" + body`.
- Print the class balance. If it's lopsided (it will be), write down what accuracy a model that
  always predicts the majority class would score. **That's your baseline to beat.**

## Part C — Train and evaluate (`train_classifier.py`)

- `TfidfVectorizer(max_features=20000, ngram_range=(1, 2))` → `LogisticRegression(max_iter=1000)`.
- Split **before** looking at test performance:
  `train_test_split(..., test_size=0.2, stratify=y, random_state=42)`.
- Report on the held-out test set: accuracy, the full `classification_report` (precision /
  recall / F1 per class), and the majority-class baseline next to it.
- Save a confusion-matrix plot (`ConfusionMatrixDisplay`) to
  `phases/01_foundations/confusion_matrix.png` and commit it.

## Part D — Read your model's mistakes

Print 5 false positives and 5 false negatives (title + true/predicted). Actually read them.
Then write `findings.md` — 5 sentences:

1. Did you beat the baseline, and by how much?
2. Which class has worse recall, and what does that mean in plain words?
3. One pattern you noticed in the errors.
4. One reason TF-IDF fundamentally can't capture (hint: word meaning / word order).
5. One thing you'd try next.

## Done when

- [ ] `fetch_issues.py` produces `data/issues_raw.jsonl` with PRs filtered out
- [ ] Class balance and majority baseline are printed and understood
- [ ] Test metrics beat the baseline; `confusion_matrix.png` committed
- [ ] `findings.md` written in your own words
- [ ] You can answer: *"Your model has 90% accuracy. Why might that be meaningless?"*

## Stretch (optional)

- Try `class_weight="balanced"` — watch what happens to precision vs recall. Which version
  would a triage team actually want?
- Look at the most important features: the largest positive/negative coefficients in the
  logistic regression, mapped back through `get_feature_names_out()`. The model will tell you
  what it thinks a bug "sounds like".
