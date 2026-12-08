"""Hybrid tutor and baseline; hints are curated rather than generated freely."""
from pathlib import Path
import json
import pandas as pd
from .retriever import HintRetriever
from .rules import detect_error, matches_rule

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT/'dataset'/'hints.csv'
NO_MATCH = 'NO_MATCH'
FALLBACK = ('I could not identify a known mistake in this step. Your step might be correct, '
            'or this problem may be outside my lessons. Review the rule you used or try a supported example.')
DEFAULT_CONFIG = dict(ngram_max=2, problem_weight=0.65, threshold=0.30)


def saved_config():
    path = ROOT/'results'/'best_config.json'
    return json.loads(path.read_text())['hybrid'] if path.exists() else DEFAULT_CONFIG.copy()


class AITutor:
    def __init__(self, path=DATA_PATH, config=None):
        self.dataset = pd.read_csv(path, dtype=str, keep_default_na=False)
        required = {'id','domain','topic','problem','wrong_step','error_type','hint_1','hint_2','hint_3'}
        if not required.issubset(self.dataset.columns) or self.dataset.empty:
            raise ValueError('Dataset is empty or missing required columns.')
        if self.dataset[list(required)].apply(lambda col: col.str.strip().eq('')).any().any():
            raise ValueError('Required fields must not be empty.')
        self.config = dict(saved_config() if config is None else config)
        self.retriever = HintRetriever(self.dataset, self.config['ngram_max'], self.config['problem_weight'])

    def select(self, problem, step, model='hybrid', ranked=None, threshold=None):
        if model not in ('baseline','hybrid'): raise ValueError('Unknown model')
        if ranked is None: ranked = self.retriever.rank(problem,step)
        threshold = self.config['threshold'] if threshold is None else threshold
        detected = detect_error(problem,step) if model=='hybrid' else None
        for row, score in (ranked[:1] if model=='baseline' else ranked):
            if score < threshold: break
            if model=='baseline' or matches_rule(row,problem,step,detected):
                return row, score
        return None, 0.0

    def predict(self, problem, step, model='hybrid', **kwargs):
        row,_ = self.select(problem,step,model,**kwargs)
        return row['error_type'] if row else NO_MATCH

    def get_hint(self, problem, step, level=1):
        problem,step = (problem or '').strip(), (step or '').strip('\n')
        if not problem or not step.strip(): return 'Enter a problem and your attempted step.', 'Input needed'
        if len(problem)>500 or len(step)>500: return 'Enter one short problem and one step (max 500 characters each).', 'Input too long'
        if level not in (1,2,3): return 'Choose hint level 1, 2 or 3.', 'Invalid hint level'
        row,score = self.select(problem,step)
        if row is None: return FALLBACK, 'No verified matching rule'
        return row[f'hint_{level}'], f"Topic: {row['topic']} | Example: {row['id']} | Similarity: {score:.2f} (not confidence)"
