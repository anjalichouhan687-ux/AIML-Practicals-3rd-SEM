% Practical 2: Arithmetic, Factorial and Fibonacci using recursion
% Run: ?- main.

arithmetic(A, B) :-
    Sum is A + B, Diff is A - B, Prod is A * B, Quot is A / B,
    format("Sum = ~w~nDifference = ~w~nProduct = ~w~nQuotient = ~w~n", [Sum, Diff, Prod, Quot]).

factorial(0, 1).
factorial(N, F) :-
    N > 0,
    N1 is N - 1,
    factorial(N1, F1),
    F is N * F1.

fib(0, 0).
fib(1, 1).
fib(N, F) :-
    N > 1,
    N1 is N - 1, N2 is N - 2,
    fib(N1, F1), fib(N2, F2),
    F is F1 + F2.

print_series(N) :-
    Last is N - 1,
    forall(between(0, Last, I), (fib(I, F), write(F), write(' '))),
    nl.

main :-
    arithmetic(20, 4),
    factorial(5, F),
    format("Factorial of 5 = ~w~n", [F]),
    write('Fibonacci series: '), print_series(10).
