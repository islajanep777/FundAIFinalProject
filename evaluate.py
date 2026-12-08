"""Tune on validation only; evaluate the selected models on held-out test data."""
from itertools import product
from pathlib import Path
import json
import pandas as pd
from sklearn.metrics import accuracy_score, precision_recall_fscore_support
from src.tutor import AITutor, NO_MATCH
ROOT = Path(__file__).resolve().parent


def metrics(expected, predicted):
    # Exact mistake classification including the no-match class.
    y, p = list(expected), list(predicted)
    precision, recall, f1, _ = precision_recall_fscore_support(y,p,average='macro',zero_division=0)
    positives = sum(t!=NO_MATCH for t in y)
    negatives = len(y)-positives
    correct_hints = sum(t==g and t!=NO_MATCH for t,g in zip(y,p))
    issued = sum(g!=NO_MATCH for g in p)
    false_hints = sum(t==NO_MATCH and g!=NO_MATCH for t,g in zip(y,p))
    return dict(n=len(y),accuracy=accuracy_score(y,p),macro_precision=precision,macro_recall=recall,macro_f1=f1,
                correct_hint_rate=correct_hints/positives if positives else 0,
                hint_precision=correct_hints/issued if issued else 0,
                hint_coverage=issued/len(y),false_hint_rate=false_hints/negatives if negatives else 0)


def classify(tutor, frame, model):
    return [tutor.predict(r.problem,r.step,model) for r in frame.itertuples()]


def run():
    data = pd.read_csv(ROOT/'dataset/evaluation.csv',dtype=str,keep_default_na=False)
    val = data[data.split=='validation'].reset_index(drop=True)
    test = data[data.split=='test'].reset_index(drop=True)
    assert len(val) and len(test)
    history = []
    for ngram, weight in product((1,2),(0.50,0.65,0.85)):
        tutor = AITutor(config=dict(ngram_max=ngram,problem_weight=weight,threshold=0.30))
        ranks = [tutor.retriever.rank(r.problem,r.step) for r in val.itertuples()]
        for threshold, model in product((0.25,0.45,0.65,0.85),('baseline','hybrid')):
            predicted = [tutor.predict(r.problem,r.step,model,ranked=ranked,threshold=threshold)
                         for r,ranked in zip(val.itertuples(),ranks)]
            history.append(dict(model=model,ngram_max=ngram,problem_weight=weight,threshold=threshold,
                                **metrics(val.expected,predicted)))
    tuning = pd.DataFrame(history)
    configs, summary, predictions, slices = {}, [], [], []
    for model in ('baseline','hybrid'):
        # Tie-break: lower false-hint rate, then higher accuracy, then simpler ngrams.
        best = tuning[tuning.model==model].sort_values(['macro_f1','false_hint_rate','accuracy','ngram_max','threshold','problem_weight'],
                    ascending=[False,True,False,True,False,True]).iloc[0]
        config = dict(ngram_max=int(best.ngram_max),problem_weight=float(best.problem_weight),threshold=float(best.threshold))
        configs[model] = config
        tutor = AITutor(config=config)
        predicted = classify(tutor,test,model)
        summary.append(dict(model=model,**config,**metrics(test.expected,predicted)))
        records = test.assign(model=model,predicted=predicted)
        predictions.append(records)
        for domain, group in records.groupby('domain'):
            slices.append(dict(model=model,domain=domain,**metrics(group.expected,group.predicted)))
    out = ROOT/'results'; out.mkdir(exist_ok=True)
    tuning.to_csv(out/'tuning.csv',index=False)
    results = pd.DataFrame(summary)
    results.to_csv(out/'test_metrics.csv',index=False)
    pd.concat(predictions,ignore_index=True).to_csv(out/'test_predictions.csv',index=False)
    pd.DataFrame(slices).to_csv(out/'domain_metrics.csv',index=False)
    (out/'best_config.json').write_text(json.dumps(configs,indent=2)+'\n')
    print('Best configurations (validation):', json.dumps(configs,indent=2))
    print('\nHeld-out test metrics:')
    print(results.round(4).to_string(index=False))
    return tuning, results

if __name__=='__main__':
    run()
