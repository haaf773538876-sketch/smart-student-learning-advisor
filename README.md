# Smart Student Learning Advisor

A hybrid AI prototype for personalized learning-path recommendation that combines **Neural Networks (MLP)**, **Fuzzy Logic**, and **Genetic Algorithms** in a single end-to-end Python pipeline.

## Architecture & Pipeline

```text
Student Metrics (Score, Response Time, Errors, Attempts)
        ↓
Neural Network (MLP Classifier — neural_network.py)
  Predicts student proficiency level (Beginner / Intermediate / Advanced)
        ↓
Fuzzy Logic Engine (fuzzy_logic.py)
  Computes recommended study difficulty (Easy / Medium / Hard)
        ↓
Genetic Algorithm Optimizer (genetic_algorithm.py)
  Searches for an optimal, duplicate-free 5-topic learning sequence
```

## Project Structure

| File | Responsibility |
|---|---|
| `main.py` | Interactive CLI entry point with input validation and pipeline orchestration |
| `data.py` | Training dataset and topic pool definition |
| `neural_network.py` | MLP classifier for student level prediction (`scikit-learn`) |
| `fuzzy_logic.py` | Fuzzy inference rules for difficulty estimation (`scikit-fuzzy`) |
| `genetic_algorithm.py` | Evolutionary optimization for learning path generation (`pygad`) |
| `requirements.txt` | Pinned Python dependencies |

## Tech Stack

- Python 3.9+
- `scikit-learn` (MLP Classifier)
- `scikit-fuzzy` (Fuzzy Inference System)
- `pygad` (Genetic Algorithm)
- `numpy` & `scipy`

## Quick Start

```bash
git clone https://github.com/haaf773538876-sketch/smart-student-learning-advisor.git
cd smart-student-learning-advisor
pip install -r requirements.txt
python main.py
```

Enter the student's **score (0–100)**, **response time (seconds)**, **number of errors**, and **number of attempts** when prompted.
