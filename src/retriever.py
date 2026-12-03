"""NLP preprocessing and fitted TF-IDF retrieval."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def normalize(text):
    return str(text).translate(str.maketrans({'−':'-', '×':'*', '÷':'/', '²':'^2', '³':'^3'}))


def retrieval_text(text):
    text = normalize(text).lower()
    text = re.sub(r'\d+(?:\.\d+)?', ' number ', text)
    # Keep operators, including ones that distinguish common coding mistakes.
    return ' '.join(re.findall(r'[a-z_]+|[+*/=^<>%()\[\]:-]', text))


class HintRetriever:
    def __init__(self, dataset, ngram_max=2, problem_weight=0.65):
        self.dataset = dataset.reset_index(drop=True)
        self.rows = self.dataset.to_dict('records')
        self.problem_weight = problem_weight
        options = dict(preprocessor=retrieval_text, tokenizer=str.split,
                       token_pattern=None, ngram_range=(1, ngram_max))
        self.problem_vectorizer = TfidfVectorizer(**options)
        self.step_vectorizer = TfidfVectorizer(**options)
        self.problem_vectors = self.problem_vectorizer.fit_transform(self.dataset['problem'])
        self.step_vectors = self.step_vectorizer.fit_transform(self.dataset['wrong_step'])

    def rank(self, problem, step):
        p = cosine_similarity(self.problem_vectorizer.transform([problem]), self.problem_vectors)[0]
        s = cosine_similarity(self.step_vectorizer.transform([step]), self.step_vectors)[0]
        scores = self.problem_weight*p + (1-self.problem_weight)*s
        return [(self.rows[i], float(scores[i])) for i in scores.argsort(kind='stable')[::-1]]
