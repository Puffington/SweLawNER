% conflict(Person, Action, PermissionCondition, ForbiddenCondition)
% Finds potential conflicts for a given person and action.

conflict(Person, Action, PermCond, ForbidCond) :-
    % Find a permission rule that applies to 'Person' for 'Action'
    permission(PermRole, Action, PermCond),
    ( PermRole = Person ; role_includes(PermRole, Person) ), % Check if Person is the role or included in it

    % Find a forbidden rule that applies to 'Person' for 'Action'
    forbidden(ForbidRole, Action, ForbidCond),
    ( ForbidRole = Person ; role_includes(ForbidRole, Person) ), % Check if Person is the role or included in it

    % Ensure the conditions for both permission and prohibition can simultaneously apply
    % This is the tricky part: if both conditions are satisfiable, it's a conflict.
    % We need to use `call/1` to execute the conditions if they are predicates.
    % Or, if they are atoms like 'always', 'not_urgent', we use applies/1.
    % We'll assume the conditions are atoms or predicate calls.
    % For simplicity, we just need to ensure the *condition terms* are the same.
    % A more robust check might involve knowing if conditions can logically intersect.
    % For now, let's assume if the *same condition* leads to both, it's a conflict.
    % Or, if both are 'always'.

    % This is a simplified conflict check: if the conditions are literally identical.
    % A real system might need more complex condition intersection logic.
    PermCond = ForbidCond,
    PermCond \= always, % If both are 'always', it's a direct conflict.
                        % If not 'always', we need to check if the specific condition applies.
                        % Let's adjust this. A conflict is if the conditions *could* both be true.
                        % The simplest form: If there's an active scenario where both are true.
    true. % This placeholder just means if we reach here, a potential conflict exists

% A more sophisticated conflict definition, checking if a *scenario* leads to conflict:
conflict_scenario(Person, Action, Scenario) :-
    permission(PermRole, Action, PermCond),
    ( PermRole = Person ; role_includes(PermRole, Person) ),

    forbidden(ForbidRole, Action, ForbidCond),
    ( ForbidRole = Person ; role_includes(ForbidRole, Person) ),

    % Try to find a scenario (set of facts/conditions) where both PermCond and ForbidCond apply
    % This part is highly dependent on how your conditions are structured.
    % If PermCond and ForbidCond are simple atoms or direct calls to facts, you can do:
    applies(PermCond),
    applies(ForbidCond),
    Scenario = [Person, Action, PermCond, ForbidCond]. % Return the details of the conflict

% A simple `role_includes` for direct user-to-role mapping:
role_includes(Role, User) :-
    user_role(User, Role). % Assumes you have facts like user_role(john, worker).

user_role(john, worker).
user_role(mary, manager).
user_role(sue, admin).
user_role(john, admin). % John is also an admin. This is where roles can overlap.% conflict(Person, Action, PermissionCondition, ForbiddenCondition)
% Finds potential conflicts for a given person and action.
conflict(Person, Action, PermCond, ForbidCond) :-
    % Find a permission rule that applies to 'Person' for 'Action'
    permission(PermRole, Action, PermCond),
    ( PermRole = Person ; role_includes(PermRole, Person) ), % Check if Person is the role or included in it

    % Find a forbidden rule that applies to 'Person' for 'Action'
    forbidden(ForbidRole, Action, ForbidCond),
    ( ForbidRole = Person ; role_includes(ForbidRole, Person) ), % Check if Person is the role or included in it

    % Ensure the conditions for both permission and prohibition can simultaneously apply
    % This is the tricky part: if both conditions are satisfiable, it's a conflict.
    % We need to use `call/1` to execute the conditions if they are predicates.
    % Or, if they are atoms like 'always', 'not_urgent', we use applies/1.
    % We'll assume the conditions are atoms or predicate calls.
    % For simplicity, we just need to ensure the *condition terms* are the same.
    % A more robust check might involve knowing if conditions can logically intersect.
    % For now, let's assume if the *same condition* leads to both, it's a conflict.
    % Or, if both are 'always'.

    % This is a simplified conflict check: if the conditions are literally identical.
    % A real system might need more complex condition intersection logic.
    PermCond = ForbidCond,
    PermCond \= always, % If both are 'always', it's a direct conflict.
                        % If not 'always', we need to check if the specific condition applies.
                        % Let's adjust this. A conflict is if the conditions *could* both be true.
                        % The simplest form: If there's an active scenario where both are true.
    true. % This placeholder just means if we reach here, a potential conflict exists

% A more sophisticated conflict definition, checking if a *scenario* leads to conflict:
conflict_scenario(Person, Action, Scenario) :-
    permission(PermRole, Action, PermCond),
    ( PermRole = Person ; role_includes(PermRole, Person) ),

    forbidden(ForbidRole, Action, ForbidCond),
    ( ForbidRole = Person ; role_includes(ForbidRole, Person) ),

    % Try to find a scenario (set of facts/conditions) where both PermCond and ForbidCond apply
    % This part is highly dependent on how your conditions are structured.
    % If PermCond and ForbidCond are simple atoms or direct calls to facts, you can do:
    applies(PermCond),
    applies(ForbidCond),
    Scenario = [Person, Action, PermCond, ForbidCond]. % Return the details of the conflict

% A simple `role_includes` for direct user-to-role mapping:
role_includes(Role, User) :-
    user_role(User, Role). % Assumes you have facts like user_role(john, worker).

user_role(john, worker).
user_role(mary, manager).
user_role(sue, admin).
user_role(john, admin). % John is also an admin. This is where roles can overlap.