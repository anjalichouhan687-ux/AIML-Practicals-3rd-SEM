% Practical 1: Simple Knowledge Base (Student-Course Database)
% Run: ?- main.

% Facts
student(janhvi).
student(rahul).
student(priya).

course(aiml).
course(dsa).
course(python).

enrolled(janhvi, aiml).
enrolled(janhvi, dsa).
enrolled(rahul, dsa).
enrolled(priya, aiml).

% Rule (clause): X and Y are classmates if they study the same course
classmate(X, Y) :- enrolled(X, C), enrolled(Y, C), X \== Y.

% Goal
main :-
    write('Students in AIML:'), nl,
    forall(enrolled(S, aiml), (write(S), nl)),
    write('Courses of janhvi:'), nl,
    forall(enrolled(janhvi, C), (write(C), nl)),
    write('Classmates of janhvi:'), nl,
    forall(classmate(janhvi, Y), (write(Y), nl)).
