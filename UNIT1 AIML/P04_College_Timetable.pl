% Practical 4: College Timetable Knowledge Base
% Run: ?- main.

% class(Day, Time, Subject, Faculty, Room)
class(monday,    '10:00', aiml,   sharma, room101).
class(monday,    '11:00', dsa,    verma,  room102).
class(tuesday,   '10:00', python, gupta,  lab1).
class(tuesday,   '11:00', aiml,   sharma, lab2).
class(wednesday, '10:00', dsa,    verma,  room101).

teaches(Faculty, Subject) :- class(_, _, Subject, Faculty, _).

main :-
    write('Subjects taught by sharma:'), nl,
    setof(S, teaches(sharma, S), Subjects),
    write(Subjects), nl,
    write('Classes on monday:'), nl,
    forall(class(monday, T, Sub, Fac, R),
           format("~w  ~w  ~w  ~w~n", [T, Sub, Fac, R])),
    write('Rooms used for dsa:'), nl,
    forall(class(Day, _, dsa, _, Room),
           format("~w: ~w~n", [Day, Room])).
