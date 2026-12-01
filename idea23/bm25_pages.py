"""BM25 page scores for a benchmark other than MMLongBench-Doc (whose come from idea1/scores.pkl).

  IDEA23_BENCH=longdocurl python bm25_pages.py      (CPU, a few minutes) writes <out>/bm25_pages.pkl

{"bm25": {qid: float[N]}, "colqwen": None}: BM25 (evidence.bm25, k1 = 1.5, b = 0.75) of the question against the PDF
text layer of each page of its document. selection.py reads it as IDEA1_SCORES for the bm25 and hybrid baselines;
the check against idea1's ColQwen run is skipped when "colqwen" is None.
"""
import pickle

import pymupdf

from common import DOC_DIR, IDEA1_SCORES, OUT, load_qa, test_questions
from evidence import bm25, tokens


def main():
    qs = test_questions(load_qa())
    pages = {}
    for d in qs.doc_id.unique():
        with pymupdf.open(DOC_DIR / d) as doc:
            pages[d] = [tokens(pg.get_text("text")) for pg in doc]
    res = {"bm25": {r.qid: bm25(r.question, pages[r.doc_id]) for r in qs.itertuples()}, "colqwen": None}
    OUT.mkdir(parents=True, exist_ok=True)
    with open(IDEA1_SCORES, "wb") as f:
        pickle.dump(res, f)
    print(f"BM25 page scores for {len(qs)} questions over {len(pages)} documents -> {IDEA1_SCORES}")


if __name__ == "__main__":
    main()
