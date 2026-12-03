# AI Tutor — Hints, Not Answers
FUNDAI Final Project | Topic 16 · Group 16

**Members:** Isla Jane L. Pueblas, Kian Kyle T. Turno, John Errol S. Cardenas

**Repository:** https://github.com/islajanep777/FundAIFinalProject

## Live demonstration
Gradio live demo link: [INSERT VERIFIED PUBLIC GRADIO URL BEFORE SUBMISSION]

The link is temporary. If it is unavailable, open Master_Notebook.ipynb in Google Colab and run all cells. Backup screenshots are included in the screenshots folder.

## Quick start
1. Open Master_Notebook.ipynb in Google Colab.
2. Use a CPU runtime and select Runtime > Restart session and run all.
3. Review the generated datasets, evaluation, tests, and probes.
4. Open the public Gradio link from the final launch cell, if available.
5. Enter a supported math or Python problem, an attempted step, and a hint level. Click Get my hint.

Example: Solve 7x + 3 = 31; attempted step: 7x = 31 + 3.

## Method and limitations
The prototype uses TF-IDF retrieval and rule-based mistake verification. It returns curated hints rather than full solutions. It covers selected algebra, fractions, exponents, derivatives, percentages and Python mistakes. No-match does not establish that an attempted step is correct. Similarity is not confidence. Evaluation uses synthetic held-out examples; performance does not establish effectiveness on real student data. Do not enter personal information.

## Submission files
- Master_Notebook.ipynb
- Final_Documentation.pdf
- README.md
- screenshots/ (Gradio UI, confusion matrices and probe tables)

The seed dataset is embedded in the notebook; a separate dataset_sample.csv is optional, not required for execution.
