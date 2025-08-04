from scheme_interpreter import parse, eval, global_env, standard_env

def runTest(test, input, output):
    try:
        expressions = input.split('\n')
        ans = None
        for a in expressions:
            a = a.strip()
            if a:
                ans = eval(parse(a), global_env)
        if ans == output:
            print("+ {} passed".format(test))
            return True
        else:
           print("- Test '" + str(test) + "' failed - Expected: " + str(output) + " | Received: " + str(ans))
           return False
    except Exception as e:
        print("- {} failed with error: {}".format(test, e))
        return False

def run_all_tests():
    tests = [
        #Arithmetics test
        ("Basic Addition", "(+ 2 3)", 5),
        ("Addition", "(+ 4 2)", 6),
        ("Subtraction", "(- 5 9)", -4),
        ("Multiplication", "(* 4 3)", 12),
        ("Division", "(/ 14 2)", 7),

        #lambda test
        ("Basic Lambda", "((lambda (x) (* x 2)) 3)", 6),
        ("Lambda single arg", "((lambda (x) (+ x 3)) 3)", 6),
        ("Lambda multi args", "((lambda (x y) (+ x y)) 3 5)", 8),

        #define test
        ("Define variable", "(define x 10)\nx", 10),
        ("Define function", "(define (square x) (* x x))\n(square 4)", 16),

        #and/or test
        ("And operation", "(and #t #t)", True),
        ("Or operation", "(or #f #t)", True),

        #if/else
        ("Basic If/Else", "(if (> 3 2) 'yes 'no)", "yes"),
        ("If true", "(if (> 5 2) 'yes 'no)", "yes"),
        ("If false", "(if (< 3 1) 'yes 'no)", "no"),

         #car, cdr, cons, quote
        ("Car", "(car '(1 4 5))", 1),
        ("Cdr", "(cdr '(1 4 5))", [4, 5]),
        ("Cons", "(cons 1 '(2 3))", [1, 2, 3]),
        ("Quote", "'(1 2 3)", [1, 2, 3]),

        #null, length
        ("Null check true", "(null? '())", True),
        ("Null check false", "(null? '(1))", False),
        ("Length", "(length '(1 2 3))", 3),

        #recursion
        ("Factorial recursion", "(define (factorial n) (if (= n 0) 1 (* n (factorial (- n 1)))))\n(factorial 5)", 120),

        #map
        ("Map function", "(map (lambda (x) (* x 2)) '(1 2 3))", [2, 4, 6]),

        #append
        ("Append lists", "(append '(1 3) '(5 6))", [1, 3, 5, 6]),
        ("Append multiple lists", "(append '(4) '(5) '(6))", [4, 5, 6]),

        #apply
        ("Apply with plus", "(apply + '(1 1 4 4))", 10),
        ("Apply with multiply", "(apply * '(2 3 5))", 30),

        #eval
        ("Eval basic expression", "(eval '(+ 1 3))", 4),
        ("Eval with defined variable", "(define x 5)\n(eval '(* x 2))", 10),
        ("Eval quoted list", "(eval '(append '(1 2) '(3 4)))", [1, 2, 3, 4]),
        ("Eval with lambda", "(eval '((lambda (x) (* x x)) 5))", 25),
        ("Eval nested expression", "(eval '(eval '(+ 2 3)))", 5),
        ("Eval with define", "(eval '(define y 8))\n(eval 'y)", 8),
        
        # Let tests
        ("Let basic", "(let ((x 5) (y 2)) (+ x y))", 7),
        ("Let with existing var", "(define x 10)\n(let ((x 1)) x)", 1),
        ("Let multiple expressions", "(let ((x 1) (y 2)) (+ x y) (* x y))", 2),
        ("Let with function", "(let ((f (lambda (x) (* x x)))) (f 8))", 64),
        ("Let with outer scope", "(define x 1)\n(let ((y 2)) (+ x y))", 3),
        
        # Let* tests
        ("Let* basic", "(let* ((x 1) (y 4)) (+ x y))", 5),
        ("Let* sequential", "(let* ((x 1) (y (+ x 1))) (* x y))", 2),
        ("Let* empty binding", "(let* () 6)", 6),
        ("Let* nested", "(let* ((x 1) (y (+ x 1)) (z (+ y 1))) (+ x y z))", 6),
        ("Let* with function", "(let* ((x 1) (f (lambda (y) (+ x y)))) (f 2))", 3),
        
        # Cond tests
        ("Cond basic", "(cond (#f 1) (#t 2) (else 3))", 2),
        ("Cond with else", "(cond (#f 1) (#f 2) (else 3))", 3),
        ("Cond no else", "(cond (#f 1) (#t 2))", 2),
        ("Cond all false", "(cond (#f 1) (#f 2))", None),
        ("Cond with computation", "(cond ((> 2 3) 1) ((< 2 3) 2) (else 3))", 2),
        ("Cond nested", "(cond ((< 1 2) (cond ((> 2 3) 1) (else 2))) (else 3))", 2),
     
    ]

    passed = 0
    total = len(tests)

    global_env.clear()
    global_env.update(standard_env())

    for test, input, expected in tests:
        if runTest(test, input, expected):
            passed += 1

    print("\nTotal tests: {}".format(total))
    print("Failed: {}".format(total - passed))
    print("Passed: {}".format(passed))
    print("Success rate: {:.2f}%".format((passed/total)*100))

if __name__ == "__main__":
    run_all_tests()