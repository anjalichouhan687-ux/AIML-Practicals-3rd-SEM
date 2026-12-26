% Practical 9: Hill Climbing (maximise f(x) = -(x-7)^2 + 49)
% Run: ?- main.

f(X, Y) :- Y is -((X - 7) * (X - 7)) + 49.

climb(X, Best) :-
    Left is X - 1, Right is X + 1,
    f(X, V), f(Left, VL), f(Right, VR),
    format("x = ~w, f(x) = ~w~n", [X, V]),
    (   VR > V, VR >= VL -> climb(Right, Best)
    ;   VL > V           -> climb(Left, Best)
    ;   Best = X ).

main :-
    climb(0, Best),
    f(Best, V),
    format("Optimum found at x = ~w with value ~w~n", [Best, V]).
