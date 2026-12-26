% Practical 7: Greedy Best-First Search
% Run: ?- main.

edge(s, a).  edge(s, b).  edge(a, c).
edge(a, d).  edge(b, e).  edge(e, g).  edge(d, g).

% h(Node, estimated distance to goal g)
h(s, 7).  h(a, 5).  h(b, 6).  h(c, 8).
h(d, 3).  h(e, 2).  h(g, 0).

% Open list items: H-Path ; the lowest H is expanded first
greedy([_-[Goal|Visited]|_], Goal, Path) :-
    reverse([Goal|Visited], Path).
greedy([_-[Node|Visited]|Rest], Goal, Path) :-
    findall(H-[Next,Node|Visited],
            ( edge(Node, Next), \+ member(Next, Visited), h(Next, H) ),
            Children),
    append(Children, Rest, Open),
    keysort(Open, Sorted),
    greedy(Sorted, Goal, Path).

main :-
    h(s, H),
    greedy([H-[s]], g, Path), !,
    format("Path found: ~w~n", [Path]).
