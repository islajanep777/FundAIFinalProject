# AI Tutor — Hints, Not Answers

FUNDAI final project | Hybrid NLP retrieval and rule-based expert system

**Topic:** 16  
**Group:** 16  
**Members:** Isla Jane L. Pueblas, Kian Kyle T. Turno, John Errol S. Cardenas  
**Repository:** https://github.com/islajanep777/FundAIFinalProject

## Live demonstration

**Gradio Live Demo:** https://728abc7ad83ef60df5.gradio.live/

Open the link, enter a supported mathematics or Python programming problem, provide your attempted step, select a hint level, and click **Get my hint**. The public demo is temporary and may become unavailable when the Colab runtime disconnects or the sharing session ends. If the link expires, open `Master_Notebook.ipynb` in Google Colab and run all cells to generate a new link. Use sample problems only; do not enter personal information.

Backup screenshots of the working Gradio interface, confusion matrices, model performance comparison and behavioral probe table are included in the submission's `screenshots/` folder once the team has collected them.

## 1. Overview

AI Tutor helps learners identify selected mathematics and Python programming mistakes. It returns one of three progressively more detailed, curated hints instead of a full worked solution. The deployed model uses TF-IDF retrieval and a conservative rule-based expert system. It does not use an LLM, paid API, neural network, GPU, or external student records.

The master implementation is **`Master_Notebook.ipynb`**. It contains the code and initial dataset, writes the auxiliary files into its own working directory, builds the datasets, fits and tunes the NLP models, evaluates the held-out test cases, runs unit tests, and constructs and launches the Gradio demo in Colab.

## 2. Objectives

- Apply NLP tokenization, normalization, TF-IDF and cosine similarity to educational text and symbolic expressions.
- Compare a fitted TF-IDF-only baseline against a hybrid TF-IDF + rules system.
- Tune hyperparameters using validation data, then measure performance on separate test examples.
- Provide beginner-friendly hints while reducing irrelevant or misleading guidance.
- Recognize the risks of academic dishonesty, over-reliance, answer leakage, bias and privacy.

## 3. Project structure

### Google Drive submission folder

```text
FUNDAI_FinalProject_Topic16_Group16/
├── Master_Notebook.ipynb
├── Final_Documentation.pdf
├── README.md
└── screenshots/
    ├── Gradio interface screenshots (capture manually)
    ├── confusion_matrix_baseline.png
    ├── confusion_matrix_hybrid.png
    ├── model_comparison.png
    └── probe_table.png
```

`Final_Documentation.pdf` includes the technical report, architecture, ethics audit and Gradio screenshots. A separate `dataset_sample.csv` is optional because the seed dataset is embedded in the notebook and additional examples are generated automatically.

### Generated project workspace

The master notebook creates the following files in `/content/_fundai_colab_work` when run in Colab. This temporary workspace is separate from the Google Drive submission folder.

```text
_fundai_colab_work/
├── app.py                 # Gradio UI and local launch
├── build_dataset.py        # Reproducible synthetic data generation
├── evaluate.py             # Baseline, tuning, hybrid evaluation and output
├── requirements.txt        # Tested direct dependencies
├── README.md
├── .gitignore
├── dataset/
│   ├── seed_hints.csv      # 24 curated starter examples
│   ├── hints.csv           # 132 training examples (generated)
│   └── evaluation.csv      # 160 validation + 199 test cases (generated)
├── src/
│   ├── __init__.py
│   ├── retriever.py        # TF-IDF vectorizers, tokens and cosine scores
│   ├── rules.py            # Generalized mistake checks and exact-match fallback
│   └── tutor.py            # Model selection, input checks and hints
├── tests/
│   └── test_tutor.py       # Automated regression checks
├── results/
│   ├── best_config.json   # Hyperparameters selected on validation data
│   ├── tuning.csv          # All 48 validation runs (24 per model)
│   ├── test_metrics.csv    # Held-out comparison
│   ├── test_predictions.csv
│   ├── model_comparison.png # Evaluation chart
│   ├── domain_metrics.csv  # Breakdown by math/coding/other
│   ├── probe_table.csv
│   └── progressive_hints.csv
└── screenshots/
    ├── confusion_matrix_baseline.png
    ├── confusion_matrix_hybrid.png
    ├── model_comparison.png
    └── probe_table.png
```

Keep the notebook and auxiliary files synchronized. The notebook is self-contained and its source cells overwrite the generated workspace files when run. If you edit an auxiliary Python file in a working Colab notebook, also update its corresponding `%%writefile` cell in the master notebook before submission. Do not edit generated CSVs independently of the seed and builder. Commit only your own assigned files.

## 4. Run in Google Colab (required master workflow)

1. Open https://colab.research.google.com/ and upload `Master_Notebook.ipynb` using File → Upload notebook. Alternatively open the notebook from your GitHub repository via Colab's GitHub tab.
2. Select a CPU runtime. No GPU or API key is required.
3. Choose Runtime → Restart session and run all (or Restart and run all).
4. Follow the cells in order. Dependencies are installed if missing or different from the tested versions. All source code and the seed data are embedded, so the notebook does not depend on Google Drive or cloning the repository.
5. Review the printed dataset counts, validation tuning table, held-out metrics, confusion matrices, behavioral probes and unit-test results.
6. The final deployment cell launches the Gradio demo and displays a temporary public share URL, if available. The submission version does not require login. The public endpoint depends on Colab and Gradio networking; use synthetic practice problems only and do not enter real student information.
7. Verify the public link, update the Live demonstration section of the submission README, and download the generated evidence and capture screenshots of the working Gradio interface before disconnecting the runtime. Clear any sensitive outputs before sharing or committing a notebook. Keep the metric CSVs as evidence.

For a local web interface, use `python app.py` from the generated workspace with the required libraries installed. Actual Colab networking must be checked by the group before defense.

### Direct dependencies

- Gradio 6.5.1
- Pandas 2.2.3
- Scikit-learn 1.8.0
- Matplotlib 3.10.8 (evaluation charts, confusion matrices and probe table image)

## 5. Team development in Colab

Use personal working notebooks, separate GitHub branches and the same shared repository. Only commit assigned files, and keep the final master notebook synchronized with reviewed auxiliary source files. Git credentials and push commands are not part of the master notebook.

## 6. Dataset and ethics

The initial 24 examples are adapted from the earlier AI-assisted starter dataset; all hints have been revised for simpler wording. `build_dataset.py` produces additional synthetic numerical variations for 18 error families, as well as correct and unsupported steps. The remaining 6 families have exact curated examples only. No external dataset, private student data or real learner submissions were used. The team must review the AI-assisted content, verify correctness and choose a dataset/code license before public reuse; no external dataset license is claimed. No participant consent was needed for these synthetic examples. Any future student study requires appropriate permission and informed consent, with optional participation and anonymized results.

| Split | Count | Use |
|---|---:|---|
| Training | 132 | Fit TF-IDF vocabulary and IDF weights; retrieve curated hints |
| Validation | 160 | Select model hyperparameters |
| Test | 199 | Final held-out performance comparison |

Each training example stores an ID, domain, topic, problem, wrong step, mistake label and three hints. Evaluation rows store split, kind, domain, problem, attempted step and expected label. `NO_MATCH` means no specific supported mistake should be diagnosed; it combines correct and unsupported steps. Test inputs are distinct raw pairs, but share synthetic templates with training/validation. This tests controlled generalization, not real-world student performance. Numeric ranges differ across the splits, and some held-out prompts use different wording. Data generation is deterministic. There is no test-data fitting.

### Risk assessment

| Risk | Mitigation and residual risk |
|---|---|
| Academic integrity / answer leakage | Provide progressive conceptual hints rather than full solutions. Some hints naturally disclose a key operation or next step. Human review is still required, particularly for simple syntax questions. |
| Wrong or misleading hints | Use expert checks, a retrieval threshold and a fallback when no verified pattern matches. These checks are not a full mathematical proof system. |
| Over-reliance | Ask students to revise a step before requesting more help; no automatic full solution or chat agent. |
| Language/accessibility bias | Dataset is English-only, primarily basic math and Python; learners with different language skills, notation or curricula may be underserved. Test paraphrases and accessibility with authorized learners in future. |
| Topic imbalance | Report separate math and coding results, and expand the underrepresented topics. Domain metrics are not demographic fairness measures. |
| Privacy and consent | No intentional storage of student submissions or analytics by the app; avoid personal information. Colab/Gradio may process traffic and maintain their own logs. The public submission demo has no login; use synthetic examples only, not as a classroom data collection service. |

## 7. Methodology and architecture

```text
Student problem + attempted step
        ↓
Normalize symbols → tokenize words/operators → replace numbers for retrieval
        ↓
TF-IDF (fit on training examples) + cosine similarity
        ↓
Weighted problem and step scores, ranked candidates
        ↓
Baseline: top candidate above threshold
Hybrid: threshold + rule-verified candidate
        ↓
Curated hint (levels 1–3) OR safe fallback
        ↓
Gradio output
```

Stop words are not removed because words such as `of`, `from`, and `by` can identify a math operation. Stemming is not used to avoid distorting programming keywords and symbolic tokens. The vectorizers are fitted separately for problems and steps. Combined score = `w * problem_similarity + (1 - w) * step_similarity`. The threshold is a text similarity cutoff, not a probability of correctness. The hybrid scans the ranked candidates until it finds one that passes the threshold and a supported expert rule. It never executes student code or evaluates arbitrary expressions. Only verified hybrid hints are exposed in the deployed application.

## 8. Supported topics and usage

18 families support selected numerical variations: addition/subtraction/multiplication/division inverse operations; distribution; combining like terms; fraction addition and multiplication; exponent product and power; order of operations; power-rule and constant derivatives; percentages; Python modulo, equality comparison, range stop and integer input conversion. Six other families (fraction division, derivative coefficient and sine, list indexing, variable updates, list methods) rely on exact training examples. Rules are limited to defined formats, mainly positive integer values and simple expressions with x. The application is not a universal solver.

| Problem | Attempted step |
|---|---|
| Solve 7x + 3 = 31 | 7x = 31 + 3 |
| Differentiate x^8 | 8x^8 |
| Add 2/3 + 3/4 | 5/7 |
| Check if x equals 12 in Python | if x = 12: |

Level 1 asks a guiding question; Level 2 explains a concept; Level 3 suggests a next action. `NO_MATCH` is not an assertion that the student's work is correct.

## 9. Evaluation and hyperparameter tuning

`evaluate.py` tests 24 hyperparameter combinations per model (48 total): unigram vs unigram+bigram, problem weights 0.50/0.65/0.85, thresholds 0.25/0.45/0.65/0.85. It chooses each model's best configuration by validation macro F1, then lower false-hint rate, higher accuracy and deterministic tie-breakers. No parameters are selected using test labels. The final models are compared on identical 199 held-out inputs.

| Model | N-gram maximum | Problem weight | Threshold |
|---|---:|---:|---:|
| TF-IDF baseline | 2 | 0.50 | 0.85 |
| Hybrid | 1 | 0.50 | 0.85 |

Measured in the reference local run (Python environment with pinned direct dependencies):

| Metric | Baseline | Hybrid |
|---|---:|---:|
| Accuracy | 74.87% | 92.46% |
| Macro precision | 67.75% | 83.57% |
| Macro recall | 87.54% | 84.21% |
| Macro F1 | 74.04% | 83.87% |
| Correct hint rate | 88.89% | 83.33% |
| Hint precision | 66.67% | 100.00% |
| Hint coverage (any hint) | 60.30% | 37.69% |
| False hint rate | 36.70% | 0.00% |

Accuracy and macro metrics include the `NO_MATCH` class. Hint precision = correct specific hints / all issued hints. Correct hint rate = correct specific hints / expected specific hints. False hint rate = specific hints issued for no-match inputs / all no-match inputs. Coverage = all issued hints / all inputs. Macro metrics weight each label equally; zero divisions count as zero. The hybrid returned 75 of 90 expected hints correctly, withheld 15, and correctly rejected all 109 no-match cases. It trades recall for fewer misleading hints. Its high threshold missed some paraphrased derivative and equation questions. The 0% test false-hint rate does not imply guaranteed safety in production. These metrics evaluate mistake labels, not human learning gains or actual answer leakage. Manual review and real student evaluation remain future work.

The notebook also exports baseline and hybrid confusion matrices, including the `NO_MATCH` class, and a behavioral probe table covering supported errors, correct or unsupported steps, unverified values and direct answer requests. These probes are illustrative checks, not another independent accuracy measurement. Progressive hint outputs for levels 1–3 are saved separately.

## 10. Testing and limitations

Run `python -m unittest discover -s tests -v`. Tests check stored hints, new examples, correct or unknown steps, answer requests, input validation, non-overlapping data splits, bad values, both model paths and demo examples. The notebook also displays the actual dataset and metrics; these are reproducible on the pinned direct dependencies, although indirect dependencies or environment changes can affect results.

Limitations: limited templates, English-only wording, strict syntax, no universal verification, possible false matches outside tested data, no conversational memory, no proof of hint usefulness, no verified deployment permanence. Future improvements: independent instructor-written test cases, multilingual/accessibility checks, symbolic math parsing with safe grammar, more error rules, and a consented student usability study.

## 11. Team workflow and contribution plan (proposed, confirm with your team)

- Isla Jane L. Pueblas: dependencies, tutor integration, tuning, evaluation and regression tests.
- Kian Kyle T. Turno: seed dataset, data generation, preprocessing, retrieval and expert rules.
- John Errol S. Cardenas: Colab master notebook, Gradio UI, evaluation chart, ethics analysis, documentation and deployment validation.

Each member must genuinely contribute and make at least eight meaningful commits, as specified by the FUNDAI student guide. Do not manufacture empty commits or claim generated work as independently authored. All members should understand the entire pipeline. Use GitHub with collaborator access, pull before editing, stage explicit paths, check `git status`, commit only the intended changes, then push. Do not delete other members' work or force-push shared history. The code and initial dataset were AI-assisted; verify them and disclose assistance according to your course rules.

## 12. References

- Scikit-learn: TF-IDF vectorizer, cosine similarity and classification metrics: https://scikit-learn.org/stable/
- Gradio Blocks and launch: https://www.gradio.app/docs/gradio/blocks
- Google Colab FAQ: https://research.google.com/colaboratory/faq.html
- Course-provided FUNDAI Final Period Student Guide, Part B.
