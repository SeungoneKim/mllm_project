# Table gold pages dropped by evidence_cont_tab0.25 at k = 5 (v2_page_fix, multi-page questions)

54 table gold pages dropped, in 38 questions.

## Stage where they are lost

| stage     |   pages |
|:----------|--------:|
| not_shown |      45 |
| no_fact   |       7 |
| no_table  |       2 |

## By document type

| doc_type                       |   no_fact |   no_table |   not_shown |   All |
|:-------------------------------|----------:|-----------:|------------:|------:|
| Academic paper                 |         1 |          0 |           6 |     7 |
| Brochure                       |         0 |          0 |           1 |     1 |
| Financial report               |         2 |          0 |          37 |    39 |
| Guidebook                      |         2 |          0 |           0 |     2 |
| Research report / Introduction |         1 |          1 |           1 |     3 |
| Tutorial/Workshop              |         1 |          1 |           0 |     2 |
| All                            |         7 |          2 |          45 |    54 |

## ColQwen2.5 rank of the dropped page (question score)

| stage     |   count |   50% |   min |   max |
|:----------|--------:|------:|------:|------:|
| no_fact   |       7 |     9 |     5 |    41 |
| no_table  |       2 |    16 |    11 |    21 |
| not_shown |      45 |    38 |     6 |   114 |

## Financial-report cases

### qid 1010, page 47 (not_shown, ColQwen rank 114 of 198)

- doc: ACTIVISIONBLIZZARD_2019_10K.pdf; gold pages [47, 69]; found [69]
- question: what is R&D to asset ratio for Activision Blizzard in FY 2019? 
- answer: 5.03%
- needs: ['R&D to asset ratio for Activision Blizzard in FY 2019']
- facts: ['Total assets for FY 2019: $19,845 million', 'Product development cost for FY 2019: $998 million', 'Software development costs are capitalized and amortized over 6 months to 2 years, but does not provide a direct R&D expense value for FY 2019']
- table text: Year Ended December 31, 2019 % of consolidated net revenues Year Ended December 31, 2018 % of consolidated net revenues Increase (Decrease) Product development $ 998 15% $ 1,101 15% $ (103)
- table text: The decrease in sales and marketing expenses for 2019, as compared to 2018, was primarily due to: Year Ended December 31, 2019 % of consolidated net revenues Year Ended December 31, 2018 % of consolidated net revenues Increase (Decrease) Sales and marketing $ 926 14% $ 1,062 14% $ (136)

### qid 1011, page 70 (not_shown, ColQwen rank 62 of 198)

- doc: ACTIVISIONBLIZZARD_2019_10K.pdf; gold pages [70, 114]; found []
- question: what is Interest Coverage Ratio for Activsion Blizzard In F2019?
- answer: 17.85
- needs: ['Interest Coverage Ratio for Activsion Blizzard in F2019']
- facts: ['List of exhibits including senior notes with interest rates and due dates (e.g., 2.300% and 3.400% notes due 2021, 2027, 2047).']
- table text: ACTIVISION BLIZZARD, INC. AND SUBSIDIARIES CONSOLIDATED STATEMENTS OF OPERATIONS (Amounts in millions, except per share data) The accompanying notes are an integral part of these Consolidated Financial Statements. , 2019 2018 2017 Net revenues Product sales $ 1,975 $ 2,255 $ 2,110 Subscription, licensing, and other revenues 4,514 5,245 4,907 Total net revenues 6,489 7,500 7,017 Costs and expenses Cost of revenues—product sales: Product costs 656 719 733 Software royalties, amortization, and inte

### qid 1011, page 114 (not_shown, ColQwen rank 39 of 198)

- doc: ACTIVISIONBLIZZARD_2019_10K.pdf; gold pages [70, 114]; found []
- question: what is Interest Coverage Ratio for Activsion Blizzard In F2019?
- answer: 17.85
- needs: ['Interest Coverage Ratio for Activsion Blizzard in F2019']
- facts: ['List of exhibits including senior notes with interest rates and due dates (e.g., 2.300% and 3.400% notes due 2021, 2027, 2047).']
- table text: Total Expected Charges Activision $ 25 Blizzard 105 King 20 Other segments (1) 40 Total $ 190
- table text: For the Years Ended December 31, , 2019 2018 2017 Interest income $ (79) $ (65) $ (24) Interest expense from debt and amortization of debt discount and deferred financing costs 90 140 162 Unrealized gain on equity investment (38) — — Other expense (income), net 1 (4) 8 Interest and other expense (income), net $ (26) $ 71 $ 146

### qid 1015, page 40 (not_shown, ColQwen rank 23 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [36, 40]; found [36]
- question: what is EBITDA  for costco in FY2021?
- answer: 8489
- needs: ['EBITDA for Costco in FY2021']
- facts: []
- table text: The accompanying notes are an integral part of these consolidated financial statements. 52 Weeks Ended 52 Weeks Ended 52 Weeks Ended August 29, 2021 August 30, 2020 September 1, 2019 CASH FLOWS FROM OPERATING ACTIVITIES Net income including noncontrolling interests $ 5,079 $ 4,059 $ 3,704 Adjustments to reconcile net income including noncontrolling interests to net cash provided by operating activities: Depreciation and amortization 1,781 1,645 1,492 Non-cash lease expense 286 194 — Stock-based 

### qid 1016, page 53 (not_shown, ColQwen rank 46 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [38, 53]; found [38]
- question: what is long-term debt of  Costco in FY 2021? Anwser in millions.
- answer: 10314
- needs: ['long-term debt of Costco in FY 2021 in millions']
- facts: ['Long-term debt, excluding current portion, for Costco in FY 2021 was $6,692 million.']
- table text: (1) Included in other long-term assets in the consolidated balance sheets. (2) Included in other current liabilities in the consolidated balance sheets. (3) Included in other long-term liabilities in the consolidated balance sheets. 2021 2020 Assets Operating lease right-of-use assets $ 2,890 $ 2,788 Finance lease assets 1,000 592 Total lease assets $ 3,890 $ 3,380 Liabilities Current Operating lease liabilities $ 222 $ 231 Finance lease liabilities 72 31 Long-term Operating lease liabilities 2,
- table text: 2021 2020 Weighted-average remaining lease term (years) Operating leases 21 21 Finance leases 22 20 Weighted-average discount rate Operating leases 2.16 % 2.23 % Finance leases 4.91 % 6.34 %

### qid 1017, page 53 (not_shown, ColQwen rank 74 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [38, 53]; found [38]
- question: what is total debt of COSTCO in FY 2021?Answer in millions.
- answer: 11407
- needs: ['total debt of COSTCO in FY 2021']
- facts: ['Total current liabilities for Costco as of August 29, 2021, were $29,441 million.', 'Long-term debt, excluding current portion, for Costco as of August 29, 2021, was $6,692 million.', 'Long-term operating lease liabilities for Costco as of August 29, 2021, were $2,642 million.', 'Other long-term liabilities for Costco as of August 29, 2021, were $2,415 million.']
- table text: (1) Included in other long-term assets in the consolidated balance sheets. (2) Included in other current liabilities in the consolidated balance sheets. (3) Included in other long-term liabilities in the consolidated balance sheets. 2021 2020 Assets Operating lease right-of-use assets $ 2,890 $ 2,788 Finance lease assets 1,000 592 Total lease assets $ 3,890 $ 3,380 Liabilities Current Operating lease liabilities $ 222 $ 231 Finance lease liabilities 72 31 Long-term Operating lease liabilities 2,
- table text: 2021 2020 Weighted-average remaining lease term (years) Operating leases 21 21 Finance leases 22 20 Weighted-average discount rate Operating leases 2.16 % 2.23 % Finance leases 4.91 % 6.34 %

### qid 1018, page 36 (not_shown, ColQwen rank 9 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [36, 38, 40, 53]; found [38]
- question: what is total debt to EBITDA ratio of COSTCO in FY2021?round your answer to three decimal places.
- answer: 1.344
- needs: ['total debt to EBITDA ratio of COSTCO in FY2021']
- facts: ['Total liabilities of $41,190 million for FY2021 (August 29, 2021).', 'Net income attributable to Costco of $5,079 million for FY2021.', 'Fiscal year end is August 29, 2021, for FY2021.', 'Net income of $5,079 million for FY2021 (August 29, 2021).']
- table text: 52 Weeks Ended 52 Weeks Ended 52 Weeks Ended August 29, 2021 August 30, 2020 September 1, 2019 REVENUE Net sales $ 192,052 $ 163,220 $ 149,351 Membership fees 3,877 3,541 3,352 Total revenue 195,929 166,761 152,703 OPERATING EXPENSES Merchandise costs 170,684 144,939 132,886 Selling, general and administrative 18,461 16,332 14,994 Preopening expenses 76 55 86 Operating income 6,708 5,435 4,737 OTHER INCOME (EXPENSE) Interest expense (171) (160) (150) Interest income and other, net 143 92 178 INC

### qid 1018, page 40 (not_shown, ColQwen rank 20 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [36, 38, 40, 53]; found [38]
- question: what is total debt to EBITDA ratio of COSTCO in FY2021?round your answer to three decimal places.
- answer: 1.344
- needs: ['total debt to EBITDA ratio of COSTCO in FY2021']
- facts: ['Total liabilities of $41,190 million for FY2021 (August 29, 2021).', 'Net income attributable to Costco of $5,079 million for FY2021.', 'Fiscal year end is August 29, 2021, for FY2021.', 'Net income of $5,079 million for FY2021 (August 29, 2021).']
- table text: The accompanying notes are an integral part of these consolidated financial statements. 52 Weeks Ended 52 Weeks Ended 52 Weeks Ended August 29, 2021 August 30, 2020 September 1, 2019 CASH FLOWS FROM OPERATING ACTIVITIES Net income including noncontrolling interests $ 5,079 $ 4,059 $ 3,704 Adjustments to reconcile net income including noncontrolling interests to net cash provided by operating activities: Depreciation and amortization 1,781 1,645 1,492 Non-cash lease expense 286 194 — Stock-based 

### qid 1018, page 53 (not_shown, ColQwen rank 73 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [36, 38, 40, 53]; found [38]
- question: what is total debt to EBITDA ratio of COSTCO in FY2021?round your answer to three decimal places.
- answer: 1.344
- needs: ['total debt to EBITDA ratio of COSTCO in FY2021']
- facts: ['Total liabilities of $41,190 million for FY2021 (August 29, 2021).', 'Net income attributable to Costco of $5,079 million for FY2021.', 'Fiscal year end is August 29, 2021, for FY2021.', 'Net income of $5,079 million for FY2021 (August 29, 2021).']
- table text: (1) Included in other long-term assets in the consolidated balance sheets. (2) Included in other current liabilities in the consolidated balance sheets. (3) Included in other long-term liabilities in the consolidated balance sheets. 2021 2020 Assets Operating lease right-of-use assets $ 2,890 $ 2,788 Finance lease assets 1,000 592 Total lease assets $ 3,890 $ 3,380 Liabilities Current Operating lease liabilities $ 222 $ 231 Finance lease liabilities 72 31 Long-term Operating lease liabilities 2,
- table text: 2021 2020 Weighted-average remaining lease term (years) Operating leases 21 21 Finance leases 22 20 Weighted-average discount rate Operating leases 2.16 % 2.23 % Finance leases 4.91 % 6.34 %

### qid 1020, page 53 (not_shown, ColQwen rank 45 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [38, 53]; found [38]
- question: what is Long-term Debt to Total Liabilities for COSTCO in FY2021? Round your answer to two decimal places.
- answer: 0.25
- needs: ['Long-term Debt to Total Liabilities for COSTCO in FY2021']
- facts: ['Long-term debt, excluding current portion for Costco in FY2021: $6,692 million.', 'Total Liabilities for Costco in FY2021: $41,190 million.']
- table text: (1) Included in other long-term assets in the consolidated balance sheets. (2) Included in other current liabilities in the consolidated balance sheets. (3) Included in other long-term liabilities in the consolidated balance sheets. 2021 2020 Assets Operating lease right-of-use assets $ 2,890 $ 2,788 Finance lease assets 1,000 592 Total lease assets $ 3,890 $ 3,380 Liabilities Current Operating lease liabilities $ 222 $ 231 Finance lease liabilities 72 31 Long-term Operating lease liabilities 2,
- table text: 2021 2020 Weighted-average remaining lease term (years) Operating leases 21 21 Finance leases 22 20 Weighted-average discount rate Operating leases 2.16 % 2.23 % Finance leases 4.91 % 6.34 %

### qid 1023, page 53 (not_shown, ColQwen rank 67 of 76)

- doc: COSTCO_2021_10K.pdf; gold pages [38, 53]; found [38]
- question: what is total debt to total assets  for costco in FY 2021?


- answer: 0.192
- needs: ['total debt to total assets ratio for costco in FY 2021']
- facts: ['Total assets for Costco in FY 2021: $59,268 million.', 'Total liabilities for Costco in FY 2021: $41,190 million.']
- table text: (1) Included in other long-term assets in the consolidated balance sheets. (2) Included in other current liabilities in the consolidated balance sheets. (3) Included in other long-term liabilities in the consolidated balance sheets. 2021 2020 Assets Operating lease right-of-use assets $ 2,890 $ 2,788 Finance lease assets 1,000 592 Total lease assets $ 3,890 $ 3,380 Liabilities Current Operating lease liabilities $ 222 $ 231 Finance lease liabilities 72 31 Long-term Operating lease liabilities 2,
- table text: 2021 2020 Weighted-average remaining lease term (years) Operating leases 21 21 Finance leases 22 20 Weighted-average discount rate Operating leases 2.16 % 2.23 % Finance leases 4.91 % 6.34 %

### qid 1031, page 43 (no_fact, ColQwen rank 9 of 72)

- doc: NETFLIX_2015_10K.pdf; gold pages [40, 43]; found [40]
- question: What is sales to working capital ratio of Neflix in FY 2015?Round your answer to two decimal places.
- answer: 3.56
- needs: ['sales to working capital ratio of Netflix in FY 2015']
- facts: ['Revenues for the year ended December 31, 2015: $6,779,511 (in thousands).', 'Working capital as of December 31, 2015: $1,902,216 (in thousands).']
- table text: NETFLIX, INC. CONSOLIDATED BALANCE SHEETS (in thousands, except share and per share data) See accompanying notes to consolidated financial statements. As of December 31, 2015 2014 Assets Current assets: Cash and cash equivalents $ 1,809,330 $ 1,113,608 Short-term investments 501,385 494,888 Current content assets, net 2,905,998 2,166,134 Other current assets 215,127 152,423 Total current assets 5,431,840 3,927,053 Non-current content assets, net 4,312,817 2,773,326 Property and equipment, net 17

### qid 1036, page 40 (not_shown, ColQwen rank 16 of 72)

- doc: NETFLIX_2015_10K.pdf; gold pages [40, 43]; found [43]
- question: what is sales to stockholder equity ratio  of Neflix in FY 2015? Round your answer to three decimal places.
- answer: 3.049
- needs: ['sales to stockholder equity ratio of Netflix in FY 2015']
- facts: ["Revenues for FY 2015: $6,779,511 (in thousands). Total stockholders' equity for FY 2015: $2,223,426 (in thousands).", "Total stockholders' equity as of December 31, 2015: $2,223,426 (in thousands).", "Total stockholders' equity as of December 31, 2015: $2,223,426 (in thousands)."]
- table text: NETFLIX, INC. CONSOLIDATED STATEMENTS OF OPERATIONS (in thousands, except per share data) See accompanying notes to consolidated financial statements. Year ended December 31, 2015 2014 2013 Revenues $ 6,779,511 $ 5,504,656 $ 4,374,562 Cost of revenues 4,591,476 3,752,760 3,117,203 Marketing 824,092 607,186 469,942 Technology and development 650,788 472,321 378,769 General and administrative 407,329 269,741 180,301 Operating income 305,826 402,648 228,347 Other income (expense): Interest expense 

### qid 1041, page 59 (not_shown, ColQwen rank 43 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found [61]
- question: what is the FY2021 inventory turnover ratio for Nike?Round your answer to two decimal places.
- answer: 3.46
- needs: ['FY2021 inventory turnover ratio for Nike']
- facts: ['Total Inventories for FY2021: $6,854 million', 'Cost of Goods Sold (COGS) for FY2021: $26,913 million (implied from the balance sheet and income statement context)']
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. YEAR ENDED MAY 31, (In millions, except per share data) 2021 2020 2019 Revenues $ 44,538 $ 37,403 $ 39,117 Cost of sales 24,576 21,162 21,643 Gross profit 19,962 16,241 17,474 Demand creation expense 3,114 3,592 3,753 Operating overhead expense 9,911 9,534 8,949 Total selling and administrative expense 13,025 13,126 12,702 Interest expense (income), net 262 89 49 Other (income) expense, net 14

### qid 1042, page 59 (not_shown, ColQwen rank 35 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found []
- question: What is receive turnover in FY2021 for Nike? Round your answer to two decimal places.
- answer:  12.35
- needs: ['receive turnover in FY2021 for Nike']
- facts: ['TOTAL NIKE, INC. REVENUES in FISCAL 2021: $44,538 million']
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. YEAR ENDED MAY 31, (In millions, except per share data) 2021 2020 2019 Revenues $ 44,538 $ 37,403 $ 39,117 Cost of sales 24,576 21,162 21,643 Gross profit 19,962 16,241 17,474 Demand creation expense 3,114 3,592 3,753 Operating overhead expense 9,911 9,534 8,949 Total selling and administrative expense 13,025 13,126 12,702 Interest expense (income), net 262 89 49 Other (income) expense, net 14

### qid 1042, page 61 (not_shown, ColQwen rank 46 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found []
- question: What is receive turnover in FY2021 for Nike? Round your answer to two decimal places.
- answer:  12.35
- needs: ['receive turnover in FY2021 for Nike']
- facts: ['TOTAL NIKE, INC. REVENUES in FISCAL 2021: $44,538 million']
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. MAY 31, (In millions) 2021 2020 ASSETS Current assets: Cash and equivalents $ 9,889 $ 8,348 Short-term investments 3,587 439 Accounts receivable, net 4,463 2,749 Inventories 6,854 7,367 Prepaid expenses and other current assets 1,498 1,653 Total current assets 26,291 20,556 Property, plant and equipment, net 4,904 4,866 Operating lease right-of-use assets, net 3,113 3,097 Identifiable intangib

### qid 1043, page 59 (not_shown, ColQwen rank 15 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found [61]
- question: What is payables  turnover in FY2021 for Nike? Round your answer to two decimal places.
- answer: 9.67
- needs: ['payables turnover for Nike in FY2021']
- facts: ['Total current liabilities for FY2021: $9,674 million; Accounts payable for FY2021: $2,836 million']
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. YEAR ENDED MAY 31, (In millions, except per share data) 2021 2020 2019 Revenues $ 44,538 $ 37,403 $ 39,117 Cost of sales 24,576 21,162 21,643 Gross profit 19,962 16,241 17,474 Demand creation expense 3,114 3,592 3,753 Operating overhead expense 9,911 9,534 8,949 Total selling and administrative expense 13,025 13,126 12,702 Interest expense (income), net 262 89 49 Other (income) expense, net 14

### qid 1045, page 59 (not_shown, ColQwen rank 21 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found []
- question: What is  cash conversion cycle in FY2021 for Nike? Round your answer to two decimal places.
- answer: 97.40
- needs: ['cash conversion cycle for Nike in FY2021']
- facts: ["Gross margin increased 140 basis points to 44.8% for fiscal 2021, and mentions lower factory cancellation charges, lower inventory obsolescence reserves, and favorable rate impact on fixed supply chain costs. Also, mentions 'lower inventory obsolescence reserves' which relates to inventory management.", "Ending inventory was down 7% compared to May 31, 2020, and mentions 'strong double-digit growth' in digital commerce and 'NIKE Direct business fueled our growth'.", "Consolidated Statements of Cash Flows for FY2021, including 'Net increase (decrease) in cash and equivalents' of $1,541 million, and 'Cash and equivalents, beginning of year' of $8,348 million. Also includes 'Cash provided (used) by operations' of $6,657 million and 'Cash provided (used) by investing activities' of $(3,800) million.", "Revenue disaggregation by segment and channel for FY2021 and FY2020, including 'Sales to Wholesale Customers' and 'Sales through Direct to Consumer'."]
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. YEAR ENDED MAY 31, (In millions, except per share data) 2021 2020 2019 Revenues $ 44,538 $ 37,403 $ 39,117 Cost of sales 24,576 21,162 21,643 Gross profit 19,962 16,241 17,474 Demand creation expense 3,114 3,592 3,753 Operating overhead expense 9,911 9,534 8,949 Total selling and administrative expense 13,025 13,126 12,702 Interest expense (income), net 262 89 49 Other (income) expense, net 14

### qid 1045, page 61 (not_shown, ColQwen rank 9 of 109)

- doc: NIKE_2021_10K.pdf; gold pages [59, 61]; found []
- question: What is  cash conversion cycle in FY2021 for Nike? Round your answer to two decimal places.
- answer: 97.40
- needs: ['cash conversion cycle for Nike in FY2021']
- facts: ["Gross margin increased 140 basis points to 44.8% for fiscal 2021, and mentions lower factory cancellation charges, lower inventory obsolescence reserves, and favorable rate impact on fixed supply chain costs. Also, mentions 'lower inventory obsolescence reserves' which relates to inventory management.", "Ending inventory was down 7% compared to May 31, 2020, and mentions 'strong double-digit growth' in digital commerce and 'NIKE Direct business fueled our growth'.", "Consolidated Statements of Cash Flows for FY2021, including 'Net increase (decrease) in cash and equivalents' of $1,541 million, and 'Cash and equivalents, beginning of year' of $8,348 million. Also includes 'Cash provided (used) by operations' of $6,657 million and 'Cash provided (used) by investing activities' of $(3,800) million.", "Revenue disaggregation by segment and channel for FY2021 and FY2020, including 'Sales to Wholesale Customers' and 'Sales through Direct to Consumer'."]
- table text: The accompanying Notes to the Consolidated Financial Statements are an integral part of this statement. MAY 31, (In millions) 2021 2020 ASSETS Current assets: Cash and equivalents $ 9,889 $ 8,348 Short-term investments 3,587 439 Accounts receivable, net 4,463 2,749 Inventories 6,854 7,367 Prepaid expenses and other current assets 1,498 1,653 Total current assets 26,291 20,556 Property, plant and equipment, net 4,904 4,866 Operating lease right-of-use assets, net 3,113 3,097 Identifiable intangib

### qid 1051, page 38 (not_shown, ColQwen rank 53 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 40]; found []
- question: What is Amazon's FY2017 days payable outstanding (DPO)?Round your answer to two decimal places. 
- answer: 97.75
- needs: ["Amazon's FY2017 days payable outstanding (DPO)"]
- facts: ['The operating cycle results in a corresponding increase in accounts payable as of December 31. Our accounts payable balance generally declines during the first three months of the year, resulting in a corresponding decline in our cash, cash equivalents, and marketable securities balances.', 'We generally have payment terms with our retail vendors that extend beyond the amount of time necessary to collect proceeds from our consumer customers. As a result of holiday sales, as of December 31 of each year, our cash, cash equivalents, and marketable securities balances typically reach their highest level (other than as a result of cash flows provided by or used in investing and financing activities).', 'As of December 31, 2017, our recorded value in equity and equity warrant investments in public and private companies was $737 million.', 'As of December 31, 2017, we had $24.3 billion of unsecured senior notes outstanding (the "Notes").']
- table text: See accompanying notes to consolidated financial statements. Year Ended December 31, 2015 2016 2017 Net product sales $ 79,268 $ 94,665 $ 118,573 Net service sales 27,738 41,322 59,293 Total net sales 107,006 135,987 177,866 Operating expenses: Cost of sales 71,651 88,265 111,934 Fulfillment 13,410 17,619 25,249 Marketing 5,254 7,233 10,069 Technology and content 12,540 16,085 22,620 General and administrative 1,747 2,432 3,674 Other operating expense, net 171 167 214 Total operating expenses 10

### qid 1051, page 40 (not_shown, ColQwen rank 44 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 40]; found []
- question: What is Amazon's FY2017 days payable outstanding (DPO)?Round your answer to two decimal places. 
- answer: 97.75
- needs: ["Amazon's FY2017 days payable outstanding (DPO)"]
- facts: ['The operating cycle results in a corresponding increase in accounts payable as of December 31. Our accounts payable balance generally declines during the first three months of the year, resulting in a corresponding decline in our cash, cash equivalents, and marketable securities balances.', 'We generally have payment terms with our retail vendors that extend beyond the amount of time necessary to collect proceeds from our consumer customers. As a result of holiday sales, as of December 31 of each year, our cash, cash equivalents, and marketable securities balances typically reach their highest level (other than as a result of cash flows provided by or used in investing and financing activities).', 'As of December 31, 2017, our recorded value in equity and equity warrant investments in public and private companies was $737 million.', 'As of December 31, 2017, we had $24.3 billion of unsecured senior notes outstanding (the "Notes").']
- table text: See accompanying notes to consolidated financial statements. December 31, 2016 2017 ASSETS Current assets: Cash and cash equivalents $ 19,334 $ 20,522 Marketable securities 6,647 10,464 Inventories 11,461 16,047 Accounts receivable, net and other 8,339 13,164 Total current assets 45,781 60,197 Property and equipment, net 29,114 48,866 Goodwill 3,784 13,350 Other assets 4,723 8,897 Total assets $ 83,402 $ 131,310 LIABILITIES AND STOCKHOLDERS’ EQUITY Current liabilities: Accounts payable $ 25,309 

### qid 1052, page 71 (not_shown, ColQwen rank 48 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 71]; found [38]
- question: what is Amazon's FY2017 Operating Profit Margin Before Depreciation? round your answer to three decimal
- answer: 0.073
- needs: ["Amazon's FY2017 Operating Profit Margin Before Depreciation"]
- facts: ['Consolidated operating income for FY2017: $4,106 million; Total operating expenses for FY2017: $173,760 million.', 'Consolidated operating income for FY2017: $4,106 million; Total operating expenses for FY2017: $173,760 million.', 'Operating income for FY2017: $4,106 million; Operating expenses for FY2017: $173,760 million.']
- table text: Total net additions to property and equipment by segment are as follows (in millions): December 31, 2015 2016 2017 North America $ 6,707 $ 10,143 $ 20,401 International 2,266 3,448 7,425 AWS 8,356 10,300 14,885 Corporate 4,509 5,223 6,155 Consolidated $ 21,838 $ 29,114 $ 48,866
- table text: (1) Includes property and equipment added under capital leases of $938 million , $1.5 billion , and $2.9 billion in 2015 , 2016 , and 2017 , and under other financing arrangements of $219 million , $849 million , and $2.9 billion in 2015 , 2016 , and 2017 . (2) Includes property and equipment added under capital leases of $3.7 billion , $4.0 billion , and $7.3 billion in 2015 , 2016 , and 2017 , and under finance leases of $81 million , $75 million , and $134 million in 2015 , 2016 , and 2017 . 

### qid 1053, page 35 (not_shown, ColQwen rank 78 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [35, 38]; found []
- question: what is Amazon's FY2017 return on asset ? round your answer to three decimal
- answer: 0.023
- needs: ["Amazon's FY2017 return on asset"]
- facts: ['Net sales and operating expenses for FY2017, but not total assets', 'Information on unearned revenue and foreign currency effects, but not total assets', 'Net sales and year-over-year growth for FY2017, but not total assets', 'Index to the document, showing where financial data is located']
- table text: Item 8. Financial Statements and Supplementary Data INDEX TO CONSOLIDATED FINANCIAL STATEMENTS Page Report of Ernst & Young LLP, Independent Registered Public Accounting Firm 36 Consolidated Statements of Cash Flows 37 Consolidated Statements of Operations 38 Consolidated Statements of Comprehensive Income 39 Consolidated Balance Sheets 40 Consolidated Statements of Stockholders’ Equity 41 Notes to Consolidated Financial Statements 42

### qid 1053, page 38 (not_shown, ColQwen rank 35 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [35, 38]; found []
- question: what is Amazon's FY2017 return on asset ? round your answer to three decimal
- answer: 0.023
- needs: ["Amazon's FY2017 return on asset"]
- facts: ['Net sales and operating expenses for FY2017, but not total assets', 'Information on unearned revenue and foreign currency effects, but not total assets', 'Net sales and year-over-year growth for FY2017, but not total assets', 'Index to the document, showing where financial data is located']
- table text: See accompanying notes to consolidated financial statements. Year Ended December 31, 2015 2016 2017 Net product sales $ 79,268 $ 94,665 $ 118,573 Net service sales 27,738 41,322 59,293 Total net sales 107,006 135,987 177,866 Operating expenses: Cost of sales 71,651 88,265 111,934 Fulfillment 13,410 17,619 25,249 Marketing 5,254 7,233 10,069 Technology and content 12,540 16,085 22,620 General and administrative 1,747 2,432 3,674 Other operating expense, net 171 167 214 Total operating expenses 10

### qid 1054, page 40 (not_shown, ColQwen rank 6 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 40]; found [38]
- question: what is Amazon's FY2017 return on equity? round your answer to three decimal
- answer: 0.109
- needs: ["Amazon's FY2017 return on equity"]
- facts: ['Net income for FY2017: $3,033 million; Total assets for FY2017: $131,310 million', "Total assets for FY2017: $131,310 million; Total stockholders' equity for FY2017: $27,709 million"]
- table text: See accompanying notes to consolidated financial statements. December 31, 2016 2017 ASSETS Current assets: Cash and cash equivalents $ 19,334 $ 20,522 Marketable securities 6,647 10,464 Inventories 11,461 16,047 Accounts receivable, net and other 8,339 13,164 Total current assets 45,781 60,197 Property and equipment, net 29,114 48,866 Goodwill 3,784 13,350 Other assets 4,723 8,897 Total assets $ 83,402 $ 131,310 LIABILITIES AND STOCKHOLDERS’ EQUITY Current liabilities: Accounts payable $ 25,309 

### qid 1055, page 38 (not_shown, ColQwen rank 6 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 64]; found []
- question: what is Amazon's FY2017 effective tax rate? round your answer to three decimal
- answer: 0.202
- needs: ["Amazon's FY2017 effective tax rate"]
- facts: ['As of December 31, 2017, we had $2.3 billion of accrued tax contingencies, of which $1.2 billion, if fully recognized, would decrease our effective tax rate.']
- table text: See accompanying notes to consolidated financial statements. Year Ended December 31, 2015 2016 2017 Net product sales $ 79,268 $ 94,665 $ 118,573 Net service sales 27,738 41,322 59,293 Total net sales 107,006 135,987 177,866 Operating expenses: Cost of sales 71,651 88,265 111,934 Fulfillment 13,410 17,619 25,249 Marketing 5,254 7,233 10,069 Technology and content 12,540 16,085 22,620 General and administrative 1,747 2,432 3,674 Other operating expense, net 171 167 214 Total operating expenses 10

### qid 1055, page 64 (not_shown, ColQwen rank 38 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 64]; found []
- question: what is Amazon's FY2017 effective tax rate? round your answer to three decimal
- answer: 0.202
- needs: ["Amazon's FY2017 effective tax rate"]
- facts: ['As of December 31, 2017, we had $2.3 billion of accrued tax contingencies, of which $1.2 billion, if fully recognized, would decrease our effective tax rate.']
- table text: Amounts included in accumulated other comprehensive loss are recorded net of their related income tax effects. Foreign currency translation adjustments Unrealized gains on available-for-sale securities Total Balances as of January 1, 2015 $ (512) $ 1 $ (511) Other comprehensive income (loss) (210) (2) (212) Balances as of December 31, 2015 (722) (1) (723) Other comprehensive income (loss) (279) 17 (262) Balances as of December 31, 2016 (1,001) 16 (985) Other comprehensive income (loss) 533 (32) 

### qid 1058, page 38 (not_shown, ColQwen rank 42 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 56, 71]; found []
- question: what is Amazon's FY2017 debt to ebitda ratio? round your answer to three decimal 
- answer: 1.93
- needs: ["Amazon's FY2017 debt to ebitda ratio"]
- facts: ['Total debt as of Dec 31, 2017: $24.9 billion; Fair value of total debt: $26.4 billion', 'Future principal payments for total debt as of Dec 31, 2017: $24,942 million', 'Earnings available for fixed charges (EBITDA-like measure) for FY2017: $4,850 million', 'Total assets and liabilities for FY2017, including long-term debt of $24,743 million']
- table text: See accompanying notes to consolidated financial statements. Year Ended December 31, 2015 2016 2017 Net product sales $ 79,268 $ 94,665 $ 118,573 Net service sales 27,738 41,322 59,293 Total net sales 107,006 135,987 177,866 Operating expenses: Cost of sales 71,651 88,265 111,934 Fulfillment 13,410 17,619 25,249 Marketing 5,254 7,233 10,069 Technology and content 12,540 16,085 22,620 General and administrative 1,747 2,432 3,674 Other operating expense, net 171 167 214 Total operating expenses 10

### qid 1058, page 56 (no_fact, ColQwen rank 6 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 56, 71]; found []
- question: what is Amazon's FY2017 debt to ebitda ratio? round your answer to three decimal 
- answer: 1.93
- needs: ["Amazon's FY2017 debt to ebitda ratio"]
- facts: ['Total debt as of Dec 31, 2017: $24.9 billion; Fair value of total debt: $26.4 billion', 'Future principal payments for total debt as of Dec 31, 2017: $24,942 million', 'Earnings available for fixed charges (EBITDA-like measure) for FY2017: $4,850 million', 'Total assets and liabilities for FY2017, including long-term debt of $24,743 million']
- table text: (1) Issued in November 2012, effective interest rate of the 2022 Notes were 2.66% . ( ) , (2) Issued in December 2014, effective interest rates of the 2019, 2021, 2024, 2034, and 2044 Notes were 2.73% , 3.43% , 3.90% , 4.92% , and 5.11% . (3) Issued in August 2017, effective interest rates of the 2020, 2023, 2024, 2027, 2037, 2047, and 2057 Notes were 2.16% , 2.56% , 2.95% , 3.25% , 3.94% , 4.13% , and 4.33% . (4) Consists of $872 million of 2025 Notes issued in December 2017 in exchange for not

### qid 1058, page 71 (not_shown, ColQwen rank 70 of 85)

- doc: AMAZON_2017_10K.pdf; gold pages [38, 56, 71]; found []
- question: what is Amazon's FY2017 debt to ebitda ratio? round your answer to three decimal 
- answer: 1.93
- needs: ["Amazon's FY2017 debt to ebitda ratio"]
- facts: ['Total debt as of Dec 31, 2017: $24.9 billion; Fair value of total debt: $26.4 billion', 'Future principal payments for total debt as of Dec 31, 2017: $24,942 million', 'Earnings available for fixed charges (EBITDA-like measure) for FY2017: $4,850 million', 'Total assets and liabilities for FY2017, including long-term debt of $24,743 million']
- table text: Total net additions to property and equipment by segment are as follows (in millions): December 31, 2015 2016 2017 North America $ 6,707 $ 10,143 $ 20,401 International 2,266 3,448 7,425 AWS 8,356 10,300 14,885 Corporate 4,509 5,223 6,155 Consolidated $ 21,838 $ 29,114 $ 48,866
- table text: (1) Includes property and equipment added under capital leases of $938 million , $1.5 billion , and $2.9 billion in 2015 , 2016 , and 2017 , and under other financing arrangements of $219 million , $849 million , and $2.9 billion in 2015 , 2016 , and 2017 . (2) Includes property and equipment added under capital leases of $3.7 billion , $4.0 billion , and $7.3 billion in 2015 , 2016 , and 2017 , and under finance leases of $81 million , $75 million , and $134 million in 2015 , 2016 , and 2017 . 

### qid 1066, page 59 (not_shown, ColQwen rank 63 of 116)

- doc: ADOBE_2015_10K.pdf; gold pages [59, 63]; found [63]
- question: what is the FY2015 operating cash flow ratio for Adobe?
- answer: 0.66
- needs: ['FY2015 operating cash flow ratio for Adobe']
- facts: ['Net cash provided by operating activities for FY2015: $1,469,502 (in thousands)']
- table text: See accompanying Notes to Consolidated Financial Statements. November 27, 2015 November 28, 2014 ASSETS Current assets: Cash and cash equivalents.................................................................................................................... $ 876,560 $ 1,117,400 Short-term investments ........................................................................................................................ 3,111,524 2,622,091 Trade receivables, net of allowances for doubtful ac

### qid 1067, page 59 (not_shown, ColQwen rank 48 of 116)

- doc: ADOBE_2015_10K.pdf; gold pages [59, 60]; found []
- question: what is roa for ADBE in FY2015?
- answer: 0.053
- needs: ['ROA for ADBE in FY2015']
- facts: ['Net income for FY2015: $629,551 thousand; Average total assets for FY2015: $1,438,000 thousand (implied from context)']
- table text: See accompanying Notes to Consolidated Financial Statements. November 27, 2015 November 28, 2014 ASSETS Current assets: Cash and cash equivalents.................................................................................................................... $ 876,560 $ 1,117,400 Short-term investments ........................................................................................................................ 3,111,524 2,622,091 Trade receivables, net of allowances for doubtful ac

### qid 1067, page 60 (not_shown, ColQwen rank 52 of 116)

- doc: ADOBE_2015_10K.pdf; gold pages [59, 60]; found []
- question: what is roa for ADBE in FY2015?
- answer: 0.053
- needs: ['ROA for ADBE in FY2015']
- facts: ['Net income for FY2015: $629,551 thousand; Average total assets for FY2015: $1,438,000 thousand (implied from context)']
- table text: See accompanying Notes to Consolidated Financial Statements. Years Ended November 27, 2015 November 28, 2014 November 29, 2013 Revenue: Subscription.............................................................................................. $ 3,223,904 $ 2,076,584 $ 1,137,856 Product...................................................................................................... 1,125,146 1,627,803 2,470,098 Services and support.............................................................

### qid 1068, page 63 (not_shown, ColQwen rank 18 of 116)

- doc: ADOBE_2015_10K.pdf; gold pages [63, 99]; found [99]
- question: What is Cash Flow to Total Debt Ratio for ADBE In FY2015?
- answer: 0.77
- needs: ['Cash Flow to Total Debt Ratio for ADBE in FY2015']
- facts: ['Total debt and capital lease obligations for FY2015: $1,907,231 (thousands).', 'Audited financial statements as of November 27, 2015, which include cash flows and debt information.', 'Fair value of senior notes as of November 27, 2015: $1.97 billion, and details on interest rate swaps.', 'Fair value of derivative instruments as of FY2015, including interest rate swaps valued at $19,821 (thousands).']
- table text: Years Ended November 27, 2015 November 28, 2014 November 29, 2013 Cash flows from operating activities: Net income..................................................................................................................... $ 629,551 $ 268,395 $ 289,985 Adjustments to reconcile net income to net cash provided by operating activities: Depreciation, amortization and accretion................................................................. 339,473 313,590 321,227 Stock-based compensation .

### qid 1072, page 25 (not_shown, ColQwen rank 40 of 75)

- doc: BESTBUY_2023_10K.pdf; gold pages [25, 39]; found []
- question: what is Return on Capital Employed for the fiscal year ending January 28, 2023? round your answer to three decimal places 
- answer: 0.263 
- needs: ['Return on Capital Employed for the fiscal year ending January 28, 2023']
- facts: ['Net earnings for fiscal year ended January 28, 2023: $1,419 million', 'Cash and cash equivalents for fiscal year ended January 28, 2023: $1,874 million; Cash and cash equivalents for fiscal year ended January 29, 2022: $2,936 million; Total cash, cash equivalents and restricted cash for fiscal year ended January 28, 2023: $2,253 million', 'Cash and cash equivalents for fiscal year ended January 28, 2023: $1,874 million; Cash and cash equivalents for fiscal year ended January 29, 2022: $2,936 million']
- table text: (1) Because retailers vary in how they record costs of operating their supply chain between cost of sales and SG&A, our gross profit rate and SG&A rate may not be comparable to other retailers' corresponding rates. For additional information regarding costs classified in cost of sales and SG&A, refer to Note 1, Summary of Significant Accounting Policies, of the Notes to Consolidated Financial Statements, included in Item 8, Financial Statements and Supplementary Data, of this Annual Report on Fo
- table text: (1) Comparable online sales are included in the comparable sales calculation. Domestic Segment Performance Summary 2023 2022 2021 Revenue $ 42,794 $ 47,830 $ 43,293 Revenue % change (10.5)% 10.5 % 7.9 % Comparable sales % change(1) (10.3)% 11.0 % 9.2 % Gross profit $ 9,106 $ 10,702 $ 9,720 Gross profit as a % of revenue 21.3 % 22.4 % 22.5 % SG&A $ 7,332 $ 7,946 $ 7,239 SG&A as a % of revenue 17.1 % 16.6 % 16.7 % Restructuring charges $ 140 $ (39) $ 133 Operating income $ 1,634 $ 2,795 $ 2,348 Op

### qid 1072, page 39 (not_shown, ColQwen rank 26 of 75)

- doc: BESTBUY_2023_10K.pdf; gold pages [25, 39]; found []
- question: what is Return on Capital Employed for the fiscal year ending January 28, 2023? round your answer to three decimal places 
- answer: 0.263 
- needs: ['Return on Capital Employed for the fiscal year ending January 28, 2023']
- facts: ['Net earnings for fiscal year ended January 28, 2023: $1,419 million', 'Cash and cash equivalents for fiscal year ended January 28, 2023: $1,874 million; Cash and cash equivalents for fiscal year ended January 29, 2022: $2,936 million; Total cash, cash equivalents and restricted cash for fiscal year ended January 28, 2023: $2,253 million', 'Cash and cash equivalents for fiscal year ended January 28, 2023: $1,874 million; Cash and cash equivalents for fiscal year ended January 29, 2022: $2,936 million']
- table text: January 28, 2023 January 29, 2022 Assets Current assets Cash and cash equivalents $ 1,874 $ 2,936 Receivables, net 1,141 1,042 Merchandise inventories 5,140 5,965 Other current assets 647 596 Total current assets 8,802 10,539 Property and equipment Land and buildings 688 671 Leasehold improvements 2,260 2,160 Fixtures and equipment 3,928 5,419 Property under finance leases 100 91 Gross property and equipment 6,976 8,341 Less accumulated depreciation 4,624 6,091 Net property and equipment 2,352 2
- table text: See Notes to Consolidated Financial Statements. q y Current liabilities Accounts payable $ 5,687 $ 6,803 Unredeemed gift card liabilities 274 316 Deferred revenue 1,116 1,103 Accrued compensation and related expenses 405 845 Accrued liabilities 843 946 Current portion of operating lease liabilities 638 648 Current portion of long-term debt 16 13 Total current liabilities 8,979 10,674 Long-term operating lease liabilities 2,164 2,061 Long-term liabilities 705 533 Long-term debt 1,160 1,216 Contin

### qid 1073, page 39 (not_shown, ColQwen rank 25 of 75)

- doc: BESTBUY_2023_10K.pdf; gold pages [39, 40]; found [40]
- question: what is After-tax Return on Average Equity  for the fiscal year ending January 28, 2023? round your answer to three decimal places
- answer: 0.488
- needs: ['After-tax Return on Average Equity for the fiscal year ending January 28, 2023']
- facts: ['Net earnings for fiscal year ended January 28, 2023: $1,419 million', 'Weighted-average common shares outstanding for fiscal year ended January 28, 2023: 224.8 million', 'Weighted-average common shares outstanding, assuming dilution for fiscal year ended January 28, 2023: 225.7 million']
- table text: January 28, 2023 January 29, 2022 Assets Current assets Cash and cash equivalents $ 1,874 $ 2,936 Receivables, net 1,141 1,042 Merchandise inventories 5,140 5,965 Other current assets 647 596 Total current assets 8,802 10,539 Property and equipment Land and buildings 688 671 Leasehold improvements 2,260 2,160 Fixtures and equipment 3,928 5,419 Property under finance leases 100 91 Gross property and equipment 6,976 8,341 Less accumulated depreciation 4,624 6,091 Net property and equipment 2,352 2
- table text: See Notes to Consolidated Financial Statements. q y Current liabilities Accounts payable $ 5,687 $ 6,803 Unredeemed gift card liabilities 274 316 Deferred revenue 1,116 1,103 Accrued compensation and related expenses 405 845 Accrued liabilities 843 946 Current portion of operating lease liabilities 638 648 Current portion of long-term debt 16 13 Total current liabilities 8,979 10,674 Long-term operating lease liabilities 2,164 2,061 Long-term liabilities 705 533 Long-term debt 1,160 1,216 Contin

### qid 1074, page 39 (not_shown, ColQwen rank 31 of 75)

- doc: BESTBUY_2023_10K.pdf; gold pages [39, 40]; found [40]
- question: What is Interest to Average Total Debt for the fiscal year ending January 28, 2023? Answer in percentage term, round to three decimal places
- answer: 2.91%
- needs: ['Interest to Average Total Debt for the fiscal year ending January 28, 2023']
- facts: ['Interest expense for the fiscal year ended January 28, 2023 was $35 million.', 'Total long-term debt as of January 28, 2023 was $1,160 million.', 'Total long-term debt as of January 29, 2022 was $1,216 million.']
- table text: January 28, 2023 January 29, 2022 Assets Current assets Cash and cash equivalents $ 1,874 $ 2,936 Receivables, net 1,141 1,042 Merchandise inventories 5,140 5,965 Other current assets 647 596 Total current assets 8,802 10,539 Property and equipment Land and buildings 688 671 Leasehold improvements 2,260 2,160 Fixtures and equipment 3,928 5,419 Property under finance leases 100 91 Gross property and equipment 6,976 8,341 Less accumulated depreciation 4,624 6,091 Net property and equipment 2,352 2
- table text: See Notes to Consolidated Financial Statements. q y Current liabilities Accounts payable $ 5,687 $ 6,803 Unredeemed gift card liabilities 274 316 Deferred revenue 1,116 1,103 Accrued compensation and related expenses 405 845 Accrued liabilities 843 946 Current portion of operating lease liabilities 638 648 Current portion of long-term debt 16 13 Total current liabilities 8,979 10,674 Long-term operating lease liabilities 2,164 2,061 Long-term liabilities 705 533 Long-term debt 1,160 1,216 Contin

### qid 1079, page 40 (not_shown, ColQwen rank 27 of 75)

- doc: BESTBUY_2023_10K.pdf; gold pages [39, 40]; found [39]
- question: what is Gross Profit to Total Assets ratio for Best Buy for the fiscal year ending January 28, 2023? Round Your answer to three decimal places.
- answer: 0.627
- needs: ['Gross Profit to Total Assets ratio for Best Buy fiscal year ending January 28, 2023']
- facts: ['Total assets for fiscal year ending Jan 28, 2023: $15,803 million', 'Total assets for fiscal year ending Jan 28, 2023: $15,803 million', 'Audited financial statements for fiscal year ending Jan 28, 2023', 'Information on inventory markdowns and vendor allowances, which are components of cost of sales and thus affect gross profit']
- table text: See Notes to Consolidated Financial Statements. Fiscal Years Ended January 28, 2023 January 29, 2022 January 30, 2021 Revenue $ 46,298 $ 51,761 $ 47,262 Cost of sales 36,386 40,121 36,689 Gross profit 9,912 11,640 10,573 Selling, general and administrative expenses 7,970 8,635 7,928 Restructuring charges 147 (34) 254 Operating income 1,795 3,039 2,391 Other income (expense): Investment income and other 28 10 38 Interest expense (35) (25) (52) Earnings before income tax expense and equity in inco
