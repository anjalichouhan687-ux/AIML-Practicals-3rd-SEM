% Practical 5: Student Performance Analysis using rules
% Run: ?- main.

marks(janhvi, 92).
marks(rahul, 65).
marks(priya, 30).
marks(aman, 81).

result(Name, topper)  :- marks(Name, M), M >= 80.
result(Name, average) :- marks(Name, M), M >= 40, M < 80.
result(Name, fail)    :- marks(Name, M), M < 40.

main :-
    forall((marks(N, M), result(N, R)),
           format("~w : ~w marks -> ~w~n", [N, M, R])).
