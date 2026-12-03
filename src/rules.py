"""Conservative rules for known error patterns; never execute student code."""
import re
from .retriever import normalize


def math_key(text):
    return re.sub(r'\s+', '', normalize(text).lower()).rstrip('.?')


def exact_key(text, domain):
    return math_key(text) if domain == 'math' else str(text).strip()


def detect_error(problem, step):
    p, s = math_key(problem), math_key(step)
    n = r'([1-9]\d{0,5})'
    solve = r'(?:solveforx:|findx:|solve)'
    simple = r'(?:simplify|combine)'
    diff = r'(?:differentiate|findthederivativeof)'
    def match(pattern):
        m = re.fullmatch(pattern, p)
        return tuple(map(int,m.groups())) if m else None

    for sign, label in [(r'\+','inverse_add'),('-', 'inverse_subtract')]:
        v = match(solve+n+'x'+sign+n+'='+n)
        if v:
            a,b,c = v
            op = '+' if label == 'inverse_add' else '-'
            if s == f'{a}x={c}{op}{b}': return label
    v = match(solve+n+'x='+n)
    if v:
        a,c = v
        # Wrong subtraction can coincidentally equal the correct solution.
        if a>1 and (c-a)*a != c and s == f'x={c}-{a}': return 'inverse_multiply'
    v = match(solve+'x/'+n+'='+n)
    if v:
        a,b = v
        if a>1 and s == f'x={b}/{a}': return 'inverse_divide'
    v = match(r'(?:expand|distribute)'+n+r'\(x\+'+n+r'\)')
    if v:
        a,b = v
        if a>1 and s == f'{a}x+{b}': return 'distribution'
    v = match(simple+n+r'x\+'+n+'x')
    if v:
        a,b = v
        if s == f'{a+b}x^2': return 'like_terms'
    v = match(r'(?:add|findthesumof)'+n+'/'+n+r'\+'+n+'/'+n)
    if v:
        a,b,c,d = v
        if s == f'{a+c}/{b+d}': return 'fraction_add'
    v = match(r'multiply'+n+'/'+n+r'\*'+n+'/'+n)
    if v:
        a,b,c,d = v
        if (a+c)*b*d != a*c*(b+d) and s == f'{a+c}/{b+d}': return 'fraction_multiply'
    v = match(simple+r'x\^'+n+r'\*x\^'+n)
    if v:
        a,b = v
        if a*b != a+b and s == f'x^{a*b}': return 'exponent_product'
    v = match(simple+r'\(x\^'+n+r'\)\^'+n)
    if v:
        a,b = v
        if a*b != a+b and s == f'x^{a+b}': return 'exponent_power'
    v = match('evaluate'+n+r'\+'+n+r'\*'+n)
    if v:
        a,b,c = v
        if c>1 and s == f'{a+b}*{c}': return 'order_operations'
    v = match(diff+r'x\^'+n)
    if v:
        a, = v
        if a>1 and s == f'{a}x^{a}': return 'derivative_power'
    v = match(diff+n)
    if v and s == str(v[0]): return 'derivative_constant'
    v = match(r'(?:find|calculate)'+n+'%of'+n)
    if v:
        a,b = v
        if s == f'{a}*{b}': return 'percentage'
    # Coding checks preserve the case of identifiers and use exact supported syntax.
    q, code = problem.strip(), step.strip()
    m = re.fullmatch(r'Find the remainder of (\d{1,6}) divided by ([1-9]\d{0,5}) in Python',q)
    if m:
        a,b = m.groups()
        if re.fullmatch(rf'{a}\s*/\s*{b}',code): return 'modulo'
    m = re.fullmatch(r'Check if ([a-zA-Z_]\w*) equals (\d{1,6}) in Python',q)
    if m:
        name,a = m.groups()
        if re.fullmatch(rf'if\s+{re.escape(name)}\s*=\s*{a}\s*:',code): return 'comparison'
    m = re.fullmatch(r'Loop from (\d{1,6}) through (\d{1,6}) in Python',q)
    if m:
        a,b = m.groups()
        if int(a)<=int(b) and re.fullmatch(rf'for\s+\w+\s+in\s+range\(\s*{a}\s*,\s*{b}\s*\)\s*:',code): return 'range_end'
    m = re.fullmatch(r'Add integer (\d{1,6}) to integer input in Python',q)
    if m and re.fullmatch(rf'input\(\)\s*\+\s*{m[1]}',code): return 'input_type'
    return None


def matches_rule(row, problem, step, detected=None):
    # General rule or an exact curated example from the training set only.
    if detected is not None:
        return row['error_type'] == detected
    domain = row['domain']
    return (exact_key(problem,domain)==exact_key(row['problem'],domain) and
            exact_key(step,domain)==exact_key(row['wrong_step'],domain))
