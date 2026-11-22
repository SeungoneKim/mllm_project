# Example Q115: one question through every query variant

**Question:** what is capitalization ratio for Best Buy for the fiscal year ending January 28, 2023? Answer in percentage term, round to one decimal places.

**Document:** `BESTBUY_2023_10K.pdf` (Financial report, 75 pages). **Gold page:** 39 (table). **Reference answer:** 29.6%

**Inventory sentence the proposers saw:** Contains no charts, tables on 36 pages, figures on 1 page (other 1), and text on 66 pages. Style: white, black, serif, formal, document.

## What each proposer wrote (blind: question + inventory only)

### Claude Opus 5.5: type `table`, draw = True

```json
{
 "element": "table",
 "values": "Long-term debt 1,160; Total equity 2,795",
 "style": "black serif, financial statement layout",
 "caption": "Consolidated Balance Sheets ($ in millions)",
 "columns": [
  "",
  "January 28, 2023",
  "January 29, 2022"
 ],
 "rows": [
  "Current portion of long-term debt",
  "Long-term debt",
  "Long-term operating lease liabilities",
  "Total liabilities",
  "Total equity",
  "Total liabilities and equity"
 ],
 "heading": "Consolidated Balance Sheets"
}
```

### Qwen2.5-VL-7B: type `table`, draw = True

```json
{
 "element": "table",
 "caption": "Capitalization Ratio for Best Buy by Fiscal Year",
 "columns": [
  "Fiscal Year Ending",
  "Capitalization Ratio"
 ],
 "rows": [
  "['January 28, 2023', '45.2%']"
 ]
}
```

## Rank of the gold page under each query (page ranked first in brackets)

| Query | Claude specs | Qwen2.5-VL-7B specs |
|---|---|---|
| Question (text) | 17 (p.22) | 17 (p.22) |
| Question as image | 15 (p.22) | 15 (p.22) |
| Spec as text, alone | 1 (p.39) | 17 (p.22) |
| Question + spec as text | 1 (p.39) | 16 (p.22) |
| Code drawing, alone | 1 (p.39) | 18 (p.22) |
| Question + code drawing | 1 (p.39) | 15 (p.22) |
| Question + generated image | 1 (p.39) | 16 (p.22) |
| Question + generic drawing | 4 (p.22) | 5 (p.22) |
| Question + drawing, other words | 4 (p.22) | 2 (p.22) |
| Question + drawing, other values | 1 (p.39) | 14 (p.22) |
| Question + other candidate type | 1 (p.39) | 6 (p.22) |
| Question + generated image, other words | 10 (p.22) | 4 (p.44) |
| Question + real crop (oracle) | 1 (p.39) | 1 (p.39) |
| Question + real crop, words painted out | 5 (p.1) | 5 (p.1) |
| Question + crop OCR text | 1 (p.39) | 1 (p.39) |

## Images

**Gold page** (`gold_page.png`)

![gold_page](gold_page.png)

**Page the question alone ranks first** (`page_ranked_first_by_question.png`)

![page_ranked_first_by_question](page_ranked_first_by_question.png)

**Question rendered as an image (control)** (`question_as_image.png`)

![question_as_image](question_as_image.png)

**Claude spec, matplotlib** (`claude_code.png`)

![claude_code](claude_code.png)

**Qwen spec, matplotlib** (`qwen7b_code.png`)

![qwen7b_code](qwen7b_code.png)

**Claude spec, Qwen-Image** (`claude_gen.png`)

![claude_gen](claude_gen.png)

**Qwen spec, Qwen-Image** (`qwen7b_gen.png`)

![qwen7b_gen](qwen7b_gen.png)

**Generic drawing of Claude's type (placeholder words)** (`claude_generic.png`)

![claude_generic](claude_generic.png)

**Claude drawing with another question's words** (`claude_pert_words.png`)

![claude_pert_words](claude_pert_words.png)

**Claude spec drawn as the other candidate type** (`claude_alt.png`)

![claude_alt](claude_alt.png)

**Qwen-Image of Claude spec with other words** (`claude_gen_pert_words.png`)

![claude_gen_pert_words](claude_gen_pert_words.png)

**Real crop of the gold element (oracle)** (`real_crop.png`)

![real_crop](real_crop.png)

**Real crop with words painted out** (`real_crop_nowords.png`)

![real_crop_nowords](real_crop_nowords.png)
