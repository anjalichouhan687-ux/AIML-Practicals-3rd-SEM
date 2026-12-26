% Practical 10: Simulated Annealing vs Hill Climbing
% Run: ?- main.

% A landscape with a local peak (x=2) and a global peak (x=8)
value(0,1).  value(1,3).  value(2,5).  value(3,4).  value(4,2).
value(5,3).  value(6,6).  value(7,8).  value(8,10). value(9,7).

neighbour(X, N) :-
    random_member(D, [-1, 1]),
    T is X + D,
    ( value(T, _) -> N = T ; N = X ).

% Plain hill climbing: move only to a better neighbour
hill(X, Best) :-
    value(X, V),
    (   member(D, [-1, 1]), N is X + D, value(N, VN), VN > V
    ->  hill(N, Best)
    ;   Best = X ).

% Simulated annealing: sometimes accept a worse move
anneal(X, T, Best, Best) :- T < 0.01, !, value(X, _).
anneal(X, T, Best, Result) :-
    neighbour(X, N),
    value(X, V), value(N, VN),
    Delta is VN - V,
    (   ( Delta > 0 ; random_float < exp(Delta / T) ) -> Next = N ; Next = X ),
    value(Next, VNext), value(Best, VBest),
    ( VNext > VBest -> NewBest = Next ; NewBest = Best ),
    T1 is T * 0.99,
    anneal(Next, T1, NewBest, Result).

main :-
    hill(0, H), value(H, VH),
    format("Hill Climbing: x = ~w, value = ~w~n", [H, VH]),
    anneal(0, 20.0, 0, S), value(S, VS),
    format("Simulated Annealing: x = ~w, value = ~w~n", [S, VS]).
