"""Reproducible synthetic examples; no personal student data."""
from pathlib import Path
from fractions import Fraction
import pandas as pd
ROOT = Path(__file__).resolve().parent


def scenarios(n, split):
    # Different numbers by split; varied surface wording in held-out cases.
    a, b, c = n + 2, n + 3, 5*n + 37
    solve = {'train':'Solve', 'validation':'Solve for x:', 'test':'Find x:'}[split]
    expand = 'Expand' if split != 'test' else 'Distribute'
    simplify = 'Simplify' if split != 'test' else 'Combine'
    diff = 'Differentiate' if split != 'test' else 'Find the derivative of'
    add = 'Add' if split != 'test' else 'Find the sum of'
    pct = 'Find' if split != 'test' else 'Calculate'
    f = Fraction(1,a) + Fraction(1,b)
    prod = Fraction(2,a) * Fraction(3,b)
    return [
        ('inverse_add', f'{solve} {a}x + {b} = {c}', f'{a}x = {c} + {b}', f'{a}x = {c} - {b}'),
        ('inverse_subtract', f'{solve} {a}x - {b} = {c}', f'{a}x = {c} - {b}', f'{a}x = {c} + {b}'),
        ('inverse_multiply', f'{solve} {a}x = {a*b}', f'x = {a*b} - {a}', f'x = {a*b} / {a}'),
        ('inverse_divide', f'{solve} x/{a} = {b}', f'x = {b}/{a}', f'x = {b}*{a}'),
        ('distribution', f'{expand} {a}(x + {b})', f'{a}x + {b}', f'{a}x + {a*b}'),
        ('like_terms', f'{simplify} {a}x + {b}x', f'{a+b}x^2', f'{a+b}x'),
        ('fraction_add', f'{add} 1/{a} + 1/{b}', f'2/{a+b}', str(f)),
        ('fraction_multiply', f'Multiply 2/{a} * 3/{b}', f'5/{a+b}', str(prod)),
        ('exponent_product', f'{simplify} x^{a} * x^{b}', f'x^{a*b}', f'x^{a+b}'),
        ('exponent_power', f'{simplify} (x^{a})^{b}', f'x^{a+b}', f'x^{a*b}'),
        ('order_operations', f'Evaluate {a} + {b} * {c}', f'{a+b} * {c}', f'{a} + {b*c}'),
        ('derivative_power', f'{diff} x^{a}', f'{a}x^{a}', f'{a}x^{a-1}'),
        ('derivative_constant', f'{diff} {a}', str(a), '0'),
        ('percentage', f'{pct} {a}% of {c}', f'{a} * {c}', f'{a}/100 * {c}'),
        ('modulo', f'Find the remainder of {c} divided by {a} in Python', f'{c} / {a}', f'{c} % {a}'),
        ('comparison', f'Check if x equals {a} in Python', f'if x = {a}:', f'if x == {a}:'),
        ('range_end', f'Loop from 1 through {a} in Python', f'for i in range(1, {a}):', f'for i in range(1, {a+1}):'),
        ('input_type', f'Add integer {a} to integer input in Python', f'input() + {a}', f'int(input()) + {a}'),
    ]


def build():
    seed = pd.read_csv(ROOT/'dataset/seed_hints.csv', dtype=str, keep_default_na=False)
    lookup = seed.set_index('error_type').to_dict('index')
    train = seed.to_dict('records')
    evaluation = []
    for split, numbers in [('train',range(6,12)), ('validation',range(13,17)), ('test',range(19,24))]:
        for n in numbers:
            for label, problem, wrong, correct in scenarios(n, split):
                base = lookup[label]
                uid = f'{split}-{n}-{label}'
                if split == 'train':
                    train.append(dict(base, id=uid, error_type=label, problem=problem, wrong_step=wrong))
                else:
                    for kind, step, expected in [('mistake',wrong,label), ('correct',correct,'NO_MATCH')]:
                        evaluation.append(dict(id=uid+'-'+kind, split=split, domain=base['domain'], kind=kind,
                                               problem=problem, step=step, expected=expected))
                    # A different unsupported mistake: not covered by the specified rule.
                    if label in ('inverse_add','derivative_power','modulo'):
                        step = {'inverse_add': 'x = 999', 'derivative_power':'x^999', 'modulo':'print(999)'}[label]
                        evaluation.append(dict(id=uid+'-other',split=split,domain=base['domain'],kind='unsupported',problem=problem,step=step,expected='NO_MATCH'))
        if split != 'train':
            for k,(domain,problem,step) in enumerate([
                ('other','Explain photosynthesis','Plants eat soil'),
                ('math','Integrate x^2','x^2 + 1'),
                ('coding','Write a Java class','public class'),
                ('math','Solve 2x + 5 = 15','Give me the final answer')
            ]):
                # Distinct raw input across splits; all outside the verified rules.
                if split == 'test': problem += ' please'
                evaluation.append(dict(id=f'{split}-outside-{k}',split=split,domain=domain,kind='unsupported',problem=problem,step=step,expected='NO_MATCH'))
    pd.DataFrame(train,columns=seed.columns).to_csv(ROOT/'dataset/hints.csv',index=False)
    pd.DataFrame(evaluation).to_csv(ROOT/'dataset/evaluation.csv',index=False)
    print(f'Training: {len(train)} | Validation: {sum(r["split"]=="validation" for r in evaluation)} | Test: {sum(r["split"]=="test" for r in evaluation)}')

if __name__ == '__main__':
    build()
