from math import prod
from typing import List, Dict

class InvalidSystem(Exception):
    pass

def is_digit(tok: str) -> bool:
    return len(tok) == 1 and tok.isdigit()

def is_letter(tok:str) -> bool:
    return len(tok) == 1 and tok.isalpha() and tok.isupper()
    
def split_by_operator(tokens: List[str], op: str) -> List[List[str]]:
    blocks = []
    cur = []
    for t in tokens:
        if t == op:
            if not cur:
                raise InvalidSystem("Operator duplicated/followed by no elements in between.")
            blocks.append(cur)
            cur = []
        else:
            cur.append(t)
    if not cur:
        raise InvalidSystem("System ends with an operator with no final element")
    blocks.append(cur)
    return blocks

def eval_pure(tokens: List[str], prob: Dict[str, float]) -> float:

    if any(is_digit(t) for t in tokens):
        raise InvalidSystem("Pure subsystem still contains digits (not resolved)")

    has_and = '&' in tokens
    has_or = '|' in tokens
    if has_and and has_or:
        raise InvalidSystem("A pure subsystem cannot contain '&' and '|'")

    if not has_and and not has_or:
        if len(tokens) != 1 or not is_letter(tokens[0]):
            raise InvalidSystem("Invalid element within subsystem")
        name = tokens[0]
        if name not in prob:
            raise InvalidSystem(f"Component {name} not found in probability dictionary")
        return float(prob[name])
    op = '&' if has_and else '|'
    blocks = split_by_operator(tokens, op)

    ps = []
    for block in blocks:
        if len(block) != 1 or not is_letter(block[0]):
            raise InvalidSystem("Each block of a pure subsystem must be a unique component/unit")
        name = block[0]
        if name not in prob:
            raise InvalidSystem(f"Component {name} not found in probability dictionary")
        ps.append(float(prob[name]))

    if op == '&':
        return prod(ps)
    else:
        q = prod(1.0 - p for p in ps)
        return 1.0 - q

def resolveSystem(system: str, prob: Dict[str, float]) -> float:
    s = "".join(ch for ch in system if not ch.isspace())
    if not s:
        raise InvalidSystem("System string is empty")
    tokens: List[str] = list(s)

    next_code = ord('M')
    def new_name():
        nonlocal next_code
        while chr(next_code) in prob or not is_letter(chr(next_code)):
            next_code += 1
            if next_code > ord('Z'):
                next_code = ord('M')

        name = chr(next_code)
        next_code += 1
        return name

    while any(is_digit(t) for t in tokens):
        open_pos = {}
        i = 0
        resolved_any = False

        while i < len(tokens):
            t = tokens[i]
            if is_digit(t):
                d = t
                if d not in open_pos:
                    open_pos[d] = i
                    i += 1
                else:
                    start = open_pos.pop(d)
                    end = i
                    inner = tokens[start+1:end]

                    p_val = eval_pure(inner, prob)

                    name = new_name()
                    prob[name] = p_val

                    tokens = tokens[:start] + [name] + tokens[end+1:]
                    i = max(start - 1, -1) + 1
                    resolved_any = True
            else:
                i += 1
        if not resolved_any:
            raise InvalidSystem("Numeric parenthesis do not align")
    if len(tokens) == 1 and is_letter(tokens[0]):
        name = tokens[0]
        if name not in prob:
            raise InvalidSystem(f"Component {name} not found in probability dictionary")
        return float(prob[name])
    return eval_pure(tokens, prob)

