

% Rule 1: If a person misses a meeting, they must be penalised
penalised(P) :- missed(meeting, P).

% Rule 2: If a person misses a meeting, they must submit a report
submitted_report(P) :- missed(meeting, P).

% Rule 3: If a person submits a report, they are excused from penalties
:- submitted_report(P), penalised(P).

