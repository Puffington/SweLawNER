:- use_module(library(clpb)).
:- use_module(library(clpfd)).

%testing stuff

% sat() is there an answer - clpb
% taut() can the expression ALWAYS be true!? - clpb
% labeling() asign truth values
parent(bob,emma).

% reverse(A, B) relates the list A with its reversal B
reverse([], []).
reverse([Element|Tail], Reversed) :-
  reverse(Tail, ReversedTail),
  append(ReversedTail, [Element], Reversed).
% A list is considered a palindrome if it equals its reversal
palindrome(List) :- reverse(List, List).

%------ Testing ----------
%add_rule(name,rule,logic) :- asserts(rule(Name, Condition))
%rule_create(Person, Rulename, Condition) :- assertz(Rulename(Person,Condition)).

% each new constraint should have, ID,logic,Bearer,action

:- dynamic abs_rule/4.

cons_rule(+,+,+).

:- dynamic restrictions/1.  % Declare dynamic predicate

:- dynamic restriction/5.

% Add a new restriction to the list
add_Con_rule(NewRule) :-
    (retract(restrictions(Current)) -> true ; Current = []),
    append(Current, [NewRule], NewList),
    assertz(restrictions(NewList)).

check_absolutions(Conflicts) :- 
  setof([Id1,Id2,Person, Action], 
          (abs_rule(Id1,Person, true, Action), abs_rule(Id2,Person, false, Action)), 
          Conflicts),
  write(Conflicts).


  
  %format('Conflict: ~w ', Conflicts).

  %write([A,B]).
% Check if an age satisfies all stored restrictions
check_voting_conflict(Age) :-
    restrictions(Age,Restrictions),   % Get stored rules
    maplist(call, Restrictions), % Apply all rules to Age
    label([Age]).         % Find all valid ages that match the rules


check_overlap(Age) :-
  catch(check_voting_conflict(Age),error(E, _), Result = "there waas an error").
  write(Result).


% with a pre specified bearer, i can check for all actions, and if there is more than one repeated, we keep it because it can overlap.
% bearer_check(Bearer, ResGroup) :-  
%     findall(Action, restriction(_, _, Bearer, Action), ResGroup),
%     length(ResGroup, Len),
%     Len > 1,
%     sort(AllActions, UniqueActions),  % sort removes duplicates
%     % write(UniqueActions).

bearer_check(Bearer, ResGroup) :-  
    findall(Action, (restriction(ID1, _, Bearer, Action,true),restriction(ID2, _, Bearer, Action,false)), ResGroup),
    msort(ResGroup, SortedActions),write(SortedActions).

% bearer_check(Bearer, ResGroup) :-  
%     findall(Action, restriction(_, _, Bearer, Action,_), ResGroup),
%     msort(ResGroup, SortedActions),write(SortedActions).

my_list([c, a, b, c, a, d]). % basic test
test_sort(Thang) :-
    my_list(List),
    sort(List, Thang),
    write(Thang).

bearer_id(Bearer, Action,X) :-
    findall(ID, restriction(ID, _, Bearer, Action), X),
    write(X).

check_voting_conflicts(Bearer, Action, [[ID1, ID2], Values]) :-
    % Get all conflict facts for this bearer/action
    findall(conflict(ID1, ID2, X),
        (
            restriction(ID1, Logic1, Bearer, Action, true),
            restriction(ID2, Logic2, Bearer, Action, false),
            X in 0..100,
            copy_term(Logic1, L1), arg(1, L1, X),
            copy_term(Logic2, L2), arg(1, L2, X),
            call(L1),
            call(L2),
            label([X])
        ),
        Conflicts),
    % Pick first pair to determine IDs (all are same IDs in this query)
    Conflicts = [conflict(ID1, ID2, _) | _],
    % Extract all X values
    findall(Val, member(conflict(_, _, Val), Conflicts), Values).


% check_voting_conflicts(Bearer, Action,X) :-
%     X in 0..100,
%     findall((ID1,ID2,Logic1,Logic2), (restriction(ID1, Logic1, Bearer, Action,true),restriction(ID2, Logic2, Bearer, Action,false)), Logics),
%     constraints_can_overlap(Logics).

% apply_copied_constraints([], _).
% apply_copied_constraints([Constraint|Rest], X) :-
%     copy_term(Constraint, NewConstraint),
%     NewConstraint =.. [Op, _OldVar, Value],  % Extract parts
%     NewConstraint =.. [Op, X, Value],        % Rebuild with X
%     call(NewConstraint),
%     apply_copied_constraints(Rest, X).

get_bearers(Result) :-  
    findall(Bearer, restriction(_, _, Bearer, _,_), Bearers),
    sort(Bearers, Result),
    write(Result).

%--------------------------overlapper----------------------------
check_rule_overlaps(Bearer, Action,Result) :-
    % 1. Use findall to get all rules for the specific Bearer/Action combo
    findall(Logic, restriction(_,Logic,Bearer,Action), Result), !,
    %append(Result, AllCon),
    label([X]).

    % 3. Use maplist to check if the logic overlaps
    %    (This is a conceptual step; you'd write a predicate like 'check_clpfd_overlap'
    %     that handles the actual overlap logic for your specific constraints)       label([logic])


find_all_group_overlaps(List) :-    % -----------------overlaps ------------------------
    % First, find all the unique GroupId's in your database.

    % Then, for each unique GroupId, find its corresponding overlaps.
    % The output will be a list of pairs: [GroupId, Overlaps].
    findall([GroupId, Overlaps],
            check_overlaps(GroupId),
            AllOverlaps).


% prolog cons for not doing negatives
% reverse search chatgpt about research papers, using an example. 
%(publicity AI)

writer(hello_world).