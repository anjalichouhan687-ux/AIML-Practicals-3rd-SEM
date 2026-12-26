% Practical 8: A* Search  (f = g + h)
% Run: ?- main.

% edge(From, To, Cost)
edge(s, a, 1).  edge(s, b, 4).  edge(a, b, 2).
edge(a, c, 5).  edge(a, d, 12). edge(b, c, 2).  edge(c, d, 3).

h(s, 7).  h(a, 6).  h(b, 4).  h(c, 2).  h(d, 0).

% Open list items: F-G-Path
astar([_-G-[Goal|Visited]|_], Goal, Path, G) :-
    reverse([Goal|Visited], Path).
astar([_-G-[Node|Visited]|Rest], Goal, Path, Cost) :-
    findall(F1-G1-[Next,Node|Visited],
            ( edge(Node, Next, C), \+ member(Next, Visited),
              h(Next, H), G1 is G + C, F1 is G1 + H ),
            Children),
    append(Children, Rest, Open),
    sort(0, @=<, Open, Sorted),
    astar(Sorted, Goal, Path, Cost).

main :-
    h(s, H),
    astar([H-0-[s]], d, Path, Cost), !,
    format("Optimal path: ~w~nTotal cost: ~w~n", [Path, Cost]).
