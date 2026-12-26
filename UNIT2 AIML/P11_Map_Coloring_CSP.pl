% Practical 11: Map Coloring as CSP (backtracking)
% Run: ?- main.

color(red).  color(green).  color(blue).

% Neighbouring regions must have different colours (map of Australia)
map(WA, NT, SA, Q, NSW, V, T) :-
    color(WA),
    color(NT),  NT \== WA,
    color(SA),  SA \== WA, SA \== NT,
    color(Q),   Q \== NT,  Q \== SA,
    color(NSW), NSW \== Q, NSW \== SA,
    color(V),   V \== SA,  V \== NSW,
    color(T).

main :-
    map(WA, NT, SA, Q, NSW, V, T), !,
    format("WA=~w NT=~w SA=~w Q=~w NSW=~w V=~w T=~w~n", [WA,NT,SA,Q,NSW,V,T]).
