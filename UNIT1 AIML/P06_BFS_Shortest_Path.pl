% Practical 6: Breadth-First Search (shortest path)
% Run: ?- main.

edge(a, b).  edge(a, c).  edge(b, d).
edge(c, e).  edge(d, f).  edge(e, f).  edge(f, g).

connected(X, Y) :- edge(X, Y) ; edge(Y, X).

% The queue stores paths (latest node is at the head)
bfs([[Goal|Visited]|_], Goal, Path) :-
    reverse([Goal|Visited], Path).
bfs([[Node|Visited]|Queue], Goal, Path) :-
    findall([Next,Node|Visited],
            ( connected(Node, Next), \+ member(Next, [Node|Visited]) ),
            NewPaths),
    append(Queue, NewPaths, UpdatedQueue),
    bfs(UpdatedQueue, Goal, Path).

main :-
    bfs([[a]], g, Path), !,
    format("Shortest path from a to g: ~w~n", [Path]).
