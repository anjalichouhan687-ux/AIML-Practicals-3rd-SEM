% Practical 12: N-Queens using backtracking
% Run: ?- main.

% Queens is a list: position = row, value = column
queens(N, Queens) :-
    numlist(1, N, Cols),
    place(Cols, [], Queens).

place([], Queens, Queens).
place(Free, Placed, Queens) :-
    select(Col, Free, Rest),
    safe(Col, Placed, 1),
    place(Rest, [Col|Placed], Queens).

% No two queens on the same diagonal
safe(_, [], _).
safe(Col, [Q|Qs], D) :-
    abs(Col - Q) =\= D,
    D1 is D + 1,
    safe(Col, Qs, D1).

print_board(Queens, N) :-
    forall(member(Q, Queens),
           ( forall(between(1, N, C),
                    ( C =:= Q -> write('Q ') ; write('. ') )),
             nl )).

main :-
    N = 4,
    queens(N, Q), !,
    format("Solution: ~w~n", [Q]),
    print_board(Q, N).
