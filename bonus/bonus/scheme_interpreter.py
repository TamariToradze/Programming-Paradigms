class Symbol(str): pass
class Number(float): pass
List = list
Symbol = str
from functools import reduce

def fortokens(chars: str) -> list:
    tokens = chars.replace('(', ' ( ').replace(')', ' ) ').replace("'", " ' ").split()
    return tokens


def parse(program: str):
    return readToken(fortokens(program))

#check tokens
def synError(t):
    if not t:
        raise SyntaxError('missing )')


def forread(t):
    A = []
    while t:
        if t[0] == ')':
            t.pop(0)
            return A
        A.append(readToken(t))
    synError(t)  # Ensure it only runs when needed


#read tokens using recursion
def readToken(tokens: list):
    if len(tokens) == 0:
        raise SyntaxError('Error OEF')
    token = tokens.pop(0)


    if token == '(':
        return forread(tokens)
    elif token == ')':
        raise SyntaxError('Error )')
    elif token == "'":
        return ['quote', readToken(tokens)]
    else:
        return helper(token)


def forbool(tok):
    if tok == '#f':
            return  False
    elif tok == '#t':
            return  True
    return Symbol(tok)

def helper(token: str):
    return Number(token) if token.isdigit() else forbool(token)


class Environment(dict):
    #Initializes the environment with parameter-value bindings.
    def __init__(self, params=(), k=(), outer=None):
        self.update(zip(params, k)) # dict constructor
        self.outer = outer

#"Recursively searches for the variable in the environment.
    def find(self, var):
        if var in self:
            return self
        elif self.outer:
            return self.outer.find(var)
        raise LookupError(f"not found")

class Procedure:
    def __init__(self, params, body, env):
       self.params = params
       self.body = body
       self.env = env

    def __call__(self, *k):
        return eval(self.body, Environment(self.params, k, self.env))

def add(result, k):
     for lst in k[1:]:
        result.extend(lst)

#Evaluates the expression `r` in the given environment `m`. 
def schemeEval(r, m=None):
    if m is None:
        m = global_env
    return eval(r, m)

#Applies function `p` to each element in `arr` and returns a list of results.
def schemeMap(p, arr):
    return list(map(p, arr))

#for append
def schemeAppend(*y):
    if not y:
        return []
    ans = list(y[0])
    add(ans, y)
    return ans
#for apply
def schemeApply(p, y):
    if not isinstance(y, List):
        return p(y)
    else:
        return p(*y)

def standard_env() -> Environment:
    env = Environment()
    import operator as p
    env.update({
        #Arithmetics
        '+': lambda *k: sum(k),
        '-': lambda a, *k: a - sum(k) if k else -a,
        '*': lambda *k: reduce(p.mul, k, 1),
        '/': lambda a, *k: a / reduce(p.mul, k, 1) if k else 1/a,
        '>': p.gt, '<': p.lt, '>=': p.ge, '<=': p.le, '=': p.eq,
        'round': round,
        'abs': abs,
       

        #append, apply, map, eval car, cdr, cons
        'car': lambda a: a[0],
        'cdr': lambda a: a[1:],
        'cons': lambda a, b: [a] + (b if isinstance(b, list) else [b]),
        'append': schemeAppend,
        'apply': schemeApply,
        'map': schemeMap,
        'eval': schemeEval,
        
        
        # length /list
        'length': len,
        'list': lambda *a: list(a),
        
        # min/max
        'max': max,
        'min': min,

        #for conditions
        'not': p.not_,
        'list?': lambda a: isinstance(a, list),
        'symbol?': lambda a: isinstance(a, Symbol),
        'null?': lambda a: a == [],
        'number?': lambda a: isinstance(a, (int, float)),
        'procedure?': lambda x: isinstance(x, Procedure),
        

        # and/or
        'or': lambda *a: any(a),
        'and': lambda *a: all(a),
        
    })
    return env


global_env = standard_env()
#Handles variable or function definitions within an environment.
def check1(e, a):
    if isinstance(a[1], list):  
        _, (var, *params), body = a
        e[var] = Procedure(params, body, e)  
    else:
        _, var, xp = a 
        e[var] = eval(xp, e)  # Ensure xp is valid before evaluating
    return None


#Evaluates a `let`-like expression by creating a new environment with local variable bindings and executing the body within it.
def check2(e, a):
    bindings = a[1]
    body = a[2:] 


    variables = [binding[0] for binding in bindings]
    values = [eval(binding[1], e) for binding in bindings]  
    newe = Environment(variables, values, e)

    ans = None
    for i in body:
        ans = eval(i, newe) 
    return ans


def notbinding(body,e):
    ans = None
    for i in body:
            ans = eval(i, e)
    return ans 

#Evaluates a `let*`-like expression, where variable bindings are processed   sequentially, each depending on previously defined variables.
def check3(e,a):
    bindings = a[1]
    body = a[2:] 
    if not bindings:
        notbinding(body, e)
    newe= Environment(outer=e)  
    for binding in bindings:
        var, val = binding[0], binding[1]
        newe[var] = eval(val, newe)
    ans = None
    for i in body:
        ans = eval(i, newe)
    return ans 

#Evaluates a `cond`-like conditional expression, where multiple clauses are checked in order, and the first true condition is executed.
def check4(e,a):
    for clause in a[1:]:
            test = clause[0]
            if test == 'else' or eval(test, e):
                return eval(clause[1], e)
    return None

#Evaluates a function call by resolving the function and its arguments  within the given environment.
def check5(e,a):
         proc = eval(a[0], e)
         k = [eval(arg, e) for arg in a[1:]]
         return proc(*k)

def forif(v,a):
    (_, test, conseq, alt) = a
    xp = conseq if eval(test, v) else alt
    return eval(xp, v)

def forq(env,a):
    (_, exp) = a
    return exp

#for eval
def eval(a, r=global_env):
    if isinstance(a, Symbol):
        return r.find(a)[a]
    elif not isinstance(a, List):
        return a
    
    #checks for if condition
    elif a[0] == 'if':
        return forif(r,a)
    
    #checks for let*
    elif a[0] == 'cond':
        return check4(r,a)
    
    #checks for lambda
    elif a[0] == 'lambda':
        (_, params, body) = a
        return Procedure(params, body, r)
    
    
    #checks for define
    elif a[0] == 'define':
      return  check1(r,a)
    
     #checks for quote
    elif a[0] == 'quote': 
        return forq(r,a)
  
    #checks for let
    elif a[0] == 'let':
       return check2(r,a)
    
    #checks for let*
    elif a[0] == 'let*':
       return check3(r,a)
    
    else:
        return check5(r,a)

#Converts a Python object into its corresponding Scheme-like string representation.
def sch(ind):
    if isinstance(ind, List):
        return '(' + ' '.join(map(sch, ind)) + ')'
    elif ind is False:
        return '#f'
    elif ind is True:
        return '#t'
    else:
        return str(ind)
#A Read-Eval-Print Loop (REPL) for a Scheme-like interpreter.
def repl():
    while True:
        try:
            value = eval(parse(input('scheme> ')))
            if value is not None:
                print(sch(value))
        except (KeyboardInterrupt, EOFError):
            break
        except Exception as exc:
            print(f"Error: {exc}")

if __name__ == '__main__':
    repl()