% Practical 3: List operations (append, reverse, member, length)
% Run: ?- main.

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).

my_reverse([], []).
my_reverse([H|T], R) :- my_reverse(T, RT), my_append(RT, [H], R).

my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).

my_length([], 0).
my_length([_|T], N) :- my_length(T, M), N is M + 1.

main :-
    my_append([1,2,3], [4,5], A),
    format("Appended list: ~w~n", [A]),
    my_reverse(A, R),
    format("Reversed list: ~w~n", [R]),
    ( my_member(3, A) -> write('3 is in the list') ; write('3 is not in the list') ), nl,
    my_length(A, N),
    format("Length: ~w~n", [N]).
