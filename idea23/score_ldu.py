"""LongDocURL's answer scorer, ported from the official eval (github.com/dengc2023/LongDocURL, utils/utils_score_v3.py,
eval_score), so that numbers on LongDocURL are scored as its authors score them.

  score(answer, pred, fmt) -> float in [0, 1]
      Int      exact match after cleaning (commas, units, $, %)
      Float    equal within 1% relative tolerance, or equal when rounded, also against answer / 100 and answer * 100
      Str      exact match for URLs, dates, phone numbers, e-mail addresses and the like; ANLS (threshold 0.5) else
      List     numbers and exact-match items: the joined lists must be equal; otherwise greedy ANLS per gold item,
               averaged, times sqrt(min(1, |gold| / |pred|)), so extra items cost partial credit
The official metric ("generalized accuracy") is the mean of these scores. Changes from the original: ast.literal_eval
instead of eval for answers that are lists written as strings, no debug prints, and our format names (common.LDU_FORMAT)
mapped back to theirs. The official pipeline first has GPT-4o pull a short answer out of a free-form reply; our reader
already answers in the short format, so the reply is scored as it is.
"""
import ast
import re
from math import isclose

FORMAT = {"Str": "String", "Int": "Integer", "Float": "Float", "List": "List", "None": "None"}


def levenshtein_distance(s1, s2):
    if len(s1) > len(s2):
        s1, s2 = s2, s1
    distances = range(len(s1) + 1)
    for i2, c2 in enumerate(s2):
        distances_ = [i2 + 1]
        for i1, c1 in enumerate(s1):
            if c1 == c2:
                distances_.append(distances[i1])
            else:
                distances_.append(1 + min((distances[i1], distances[i1 + 1], distances_[-1])))
        distances = distances_
    return distances[-1]


def anls_compute(groundtruth, prediction, threshold=0.5):
    dist = levenshtein_distance(groundtruth, prediction)
    length = max(len(groundtruth.upper()), len(prediction.upper()))
    value = 0.0 if length == 0 else float(dist) / float(length)
    anls = 1.0 - value
    if anls <= threshold:
        anls = 0.0
    return anls


def is_float_equal(reference, prediction, include_percentage=False, is_close=False):
    def get_precision(gt_ans):
        precision = 3
        if "." in str(gt_ans):
            precision = len(str(gt_ans).split(".")[-1])
        return precision

    reference = float(str(reference).strip().rstrip("%").strip())
    try:
        prediction = float(str(prediction).strip().rstrip("%").strip())
    except ValueError:
        return False
    gt_result = [reference / 100, reference, reference * 100] if include_percentage else [reference]
    for item in gt_result:
        try:
            if is_close and isclose(item, prediction, rel_tol=0.01):
                return True
            precision = max(min(get_precision(prediction), get_precision(item)), 2)
            if round(prediction, precision) == round(item, precision):
                return True
        except Exception:
            continue
    return False


def get_clean_string(s):
    """As the original, including its str.rstrip(characters) unit stripping."""
    s = str(s).lower().strip()
    s = s.replace(",", "")
    for unit in ("kg", "mm", "m", "meters", "acres", "minutes", "mile", "miles", "million", "thousand", "billion"):
        if s.endswith(unit):
            s = s.rstrip(unit).strip()
    s = re.sub(r"\s*\([^)]*\)", "", s).strip()
    s = re.sub(r"^['\"]|['\"]$", "", s).strip()
    s = s.strip().lstrip("$").strip()
    s = s.strip().lstrip("£").strip()
    s = s.strip().rstrip("%").strip()
    return s


def is_exact_match(s):
    return bool("https://" in s or s.endswith(".py") or s.endswith("ipynb") or s.startswith("page")
                or re.fullmatch(r"\b\d+(-\d+|\s\d+)?\b", s) or "a.m." in s or "p.m." in s
                or re.fullmatch(r"\b\d{4}[-\s]\d{2}[-\s]\d{2}\b", s) or re.fullmatch(r"\b\d{4}[-\s]\d{2}\b", s)
                or re.fullmatch(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", s))


def isfloat(num):
    try:
        float(num)
        return True
    except (TypeError, ValueError):
        return False


def as_list(x):
    if isinstance(x, str) and x.startswith("["):
        try:
            x = ast.literal_eval(x)
        except (ValueError, SyntaxError):
            pass
    return x if isinstance(x, list) else [x]


def no_commas(s):
    return "".join(x.strip() for x in s.split(",")) if re.findall(r"\d+,\s*\d+", s, re.DOTALL) else s


def eval_score(gt, pred, answer_type):
    if answer_type == "Integer":
        try:
            gt = int(no_commas(get_clean_string(str(gt))))
        except ValueError:
            pass
        try:
            pred = int(no_commas(get_clean_string(str(pred))))
        except ValueError:
            pred = ""
        return float(gt == pred)
    if answer_type == "Float":
        gt, pred = no_commas(get_clean_string(str(gt))), no_commas(get_clean_string(str(pred)))
        try:
            gt = float(gt)
        except ValueError:
            pass
        try:
            pred = float(pred)
        except ValueError:
            pred = str(pred)
        try:
            return float(is_float_equal(gt, pred, include_percentage=True, is_close=True))
        except Exception:
            return 0.0
    if answer_type in ("String", "None"):
        gt, pred = get_clean_string(gt), get_clean_string(pred)
        return float(gt == pred) if is_exact_match(gt) else anls_compute(gt, pred)
    gt, pred = as_list(gt), as_list(pred)
    if not pred or not gt:
        return 0.0
    if isinstance(gt[0], dict):
        gt = ["-".join(str(v) for v in x.values()) for x in gt]
    if isinstance(pred[0], dict):
        pred = ["-".join(str(v) for v in x.values()) for x in pred]
    gt, pred = [get_clean_string(a) for a in gt], [get_clean_string(a) for a in pred]
    if isfloat(gt[0]) or is_exact_match(gt[0]):
        return float("-".join(gt) == "-".join(pred))
    greedy = [max(anls_compute(str(g), str(p)) for p in pred) for g in gt]
    return float(sum(greedy) / len(gt) * min(1, len(gt) / len(pred)) ** 0.5)


def score(answer, pred, fmt):
    return eval_score(answer, "" if pred is None else pred, FORMAT.get(fmt, fmt))


class Binary:
    """The scorer analyze.py and tables_post.py call on LongDocURL (common.answer_scorer): 1 when the official score
    is at least 0.5, else 0, so that accuracy and the paired tests count questions as on MMLongBench-Doc. ANLS is 0
    below 0.5 anyway; the threshold matters only for lists, where extra or missing items give partial credit."""

    @staticmethod
    def score(answer, pred, fmt):
        return float(score(answer, pred, fmt) >= 0.5)
