# AI Tutor — Hint-Based Intelligent Tutoring System

## Project Overview

AI Tutor is an intelligent educational application
designed to assist students in solving mathematical
and programming problems by providing hints instead
of direct answers.

The system analyzes a student's problem and attempted
solution using Natural Language Processing (NLP),
TF-IDF retrieval, cosine similarity, and a rule-based
expert system.

Its primary goal is to promote independent learning,
critical thinking, and academic integrity.

## Objectives

- Develop an AI-powered hint-based tutoring system.
- Apply TF-IDF for problem similarity retrieval.
- Implement rules to verify common student mistakes.
- Provide progressive hints instead of final answers.
- Reduce incorrect or unrelated AI-generated guidance.
- Encourage students to solve problems independently.

## Features

- Mathematical problem assistance
- Python programming assistance
- Student mistake identification for supported cases
- TF-IDF similarity retrieval
- Rule-based mistake verification
- Three progressive hint levels
- Custom educational dataset
- Interactive Gradio interface
- Input validation
- Safe fallback for unsupported problems
- Automated testing
- No external AI API required

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| Gradio | User interface |
| Pandas | Dataset management |
| Scikit-learn | TF-IDF and cosine similarity |
| Regular Expressions | Pattern recognition |
| CSV | Educational knowledge base |
| Unittest | Automated testing |

## AI Techniques

### 1. Natural Language Processing

The system preprocesses student input by normalizing
mathematical symbols, converting text to lowercase,
grouping numeric values, and extracting tokens.

### 2. TF-IDF Retrieval

Term Frequency-Inverse Document Frequency converts
problems and incorrect steps into numerical vectors.

These vectors represent the importance of terms
within the dataset.

### 3. Cosine Similarity

Cosine similarity compares the student's input with
existing problems in the knowledge base.

The combined retrieval score is calculated as:

    Score = 0.65 * Problem Similarity
          + 0.35 * Step Similarity

The top five matching examples are retrieved.

### 4. Rule-Based Expert System

The expert system verifies whether a retrieved
example matches the student's mistake.

The system uses exact matching and supported
mathematical patterns to validate candidate hints.

A hint is returned only when the similarity
threshold and expert rule requirements are met.

## System Architecture

    Student Input
         |
         v
    NLP Preprocessing
         |
         v
    TF-IDF Vectorization
         |
         v
    Cosine Similarity
         |
         v
    Retrieve Similar Examples
         |
         v
    Rule-Based Expert System
         |
         v
    Hint Selection / Safe Fallback
         |
         v
    Gradio Output

## Project Structure

    AI-Tutor/
    |
    |-- app.py
    |-- requirements.txt
    |-- README.md
    |-- .gitignore
    |
    |-- data/
    |   |-- hints.csv
    |
    |-- src/
    |   |-- __init__.py
    |   |-- retriever.py
    |   |-- rules.py
    |   |-- tutor.py
    |
    |-- tests/
        |-- test_tutor.py

## File Descriptions

| File | Description |
|------|-------------|
| app.py | Gradio interface |
| hints.csv | Custom educational dataset |
| retriever.py | NLP and TF-IDF implementation |
| rules.py | Rule-based expert system |
| tutor.py | Main AI processing logic |
| test_tutor.py | Automated system tests |
| requirements.txt | Python dependencies |
| .gitignore | Files excluded from Git |
| README.md | Project documentation |

## Dataset

The initial dataset contains 24 educational examples:

- 17 mathematical problems
- 7 Python programming problems
- 72 progressive hints

Each dataset entry contains:

- Unique ID
- Domain
- Topic
- Original problem
- Incorrect student step
- Error type
- Level 1 hint
- Level 2 hint
- Level 3 hint

## Installation

Python 3.11 or 3.12 is recommended.

Open the project folder in Visual Studio Code.

Create a virtual environment:

    python -m venv .venv

Install the required libraries on Windows:

    .venv\Scripts\python.exe -m pip install -r requirements.txt

## Running the Application

Run the following command:

    .venv\Scripts\python.exe app.py

Open the local URL displayed in the terminal:

    http://127.0.0.1:7860

## How to Use

1. Enter a mathematical or programming problem.
2. Enter your attempted solution or incorrect step.
3. Select your preferred hint level.
4. Click Get a hint.
5. Review the hint provided by the AI Tutor.
6. Attempt to correct your solution independently.

## Hint Levels

### Level 1 — Gentle Guidance

Provides a guiding question that encourages
the student to reflect on their mistake.

### Level 2 — Concept Reminder

Reminds the student of the relevant mathematical
or programming concept.

### Level 3 — Specific Guidance

Provides more detailed instructions without
explicitly supplying the complete final answer.

## Example

Problem:

    Solve 2x + 5 = 15

Incorrect step:

    2x = 15 + 5

AI Tutor Hint:

    Look at the operation involving the constant.
    Which inverse operation would undo it?

## Ethical Considerations

### Academic Integrity

The application provides guidance instead of
complete answers to discourage academic dishonesty.

### AI Hallucination

The system uses curated hints and expert rules
instead of unrestricted generative AI.

Unsupported mistakes receive a fallback response.

### Over-Reliance on AI

Students are encouraged to revise their own
solutions before requesting additional hints.

### Data Privacy

The application runs locally and does not require
personal information or external AI services.

## Testing

Run the automated tests:

    .venv\Scripts\python.exe -m unittest discover -s tests -v

The tests cover:

- Dataset hint retrieval
- Previously unseen linear equation variations
- Correct intermediate steps
- Unsupported problems
- Empty input
- Invalid hint levels
- Direct answer requests
- Similar but unverified mistakes

## Evaluation Metrics

Future evaluation may measure:

- Retrieval accuracy
- Mistake detection precision
- Hint relevance
- Hint usefulness
- Answer leakage rate
- Supported problem coverage

An independent test dataset should be used to
compare TF-IDF-only retrieval against the proposed
hybrid AI approach.

## Limitations

- Limited initial dataset.
- Most topics require a matching curated example.
- Only selected linear equation patterns generalize.
- Cannot verify all mathematical expressions.
- Cannot understand all programming languages.
- Similarity scores are not confidence probabilities.
- Hints require human review for accuracy and leakage.
- Correct steps are not universally recognized.

## Future Improvements

- Expand the educational dataset.
- Support additional mathematical topics.
- Add more programming languages.
- Implement additional expert rules.
- Introduce symbolic mathematical verification.
- Add student progress tracking.
- Improve adaptive hint selection.
- Conduct student usability testing.

## Project Type

Artificial Intelligence — Educational Technology

## Authors

Developed by:

- John Errol S. Cardenas
- Isla Jane L. Pueblas
- Kian Kyle T. Turno

## Academic Information

Course: Fundamentals of Artificial Intelligence (09282)

Program: Bachelor of Science in Computer Science with Specialization in Artificial Intelligence

Institution: University of Cebu - Main

## Disclaimer

This application is an educational prototype.
It is intended to support learning and should
not replace independent problem-solving or
professional instruction.
