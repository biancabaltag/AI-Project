"""Service for generating and evaluating CSP Backtracking questions with FC, MRV, AC-3."""

import random
import copy
from app.services.scoring_service import calculate_dynamic_score


def generate_csp_problem(num_variables=3, domain_size=3):
    """Generate a random CSP problem with variables, domains, and constraints.
    
    Returns:
        dict with:
        - variables: list of variable names (e.g., ['X1', 'X2', 'X3'])
        - domains: dict {var: [values]}
        - constraints: list of binary constraints {var1, var2, type, params}
        - partial_assignment: dict {var: value} (some variables already assigned)
    """
    # Generate variable names
    variables = [f"X{i+1}" for i in range(num_variables)]
    
    # Generate domains (e.g., [1, 2, 3] for each variable)
    domains = {var: list(range(1, domain_size + 1)) for var in variables}
    
    # Generate binary constraints (e.g., X1 != X2, X1 < X3)
    constraints = []
    constraint_types = ['neq', 'lt', 'gt']
    
    # Add a few random constraints
    num_constraints = min(num_variables, random.randint(2, num_variables))
    used_pairs = set()
    
    for _ in range(num_constraints):
        var1 = random.choice(variables)
        var2 = random.choice([v for v in variables if v != var1])
        pair = tuple(sorted([var1, var2]))
        
        if pair not in used_pairs:
            used_pairs.add(pair)
            ctype = random.choice(constraint_types)
            constraints.append({
                'var1': var1,
                'var2': var2,
                'type': ctype  # 'neq' (!=), 'lt' (<), 'gt' (>)
            })
    
    # Create a valid complete solution first
    solution = solve_csp_simple(variables, domains, constraints)
    if not solution:
        # If no solution, relax constraints
        constraints = [c for c in constraints if c['type'] == 'neq'][:num_variables-1]
        solution = solve_csp_simple(variables, domains, constraints)
    
    # Create partial assignment (assign first 1-2 variables)
    num_assigned = min(1, len(variables) - 1) if len(variables) > 2 else 0
    if num_assigned > 0 and solution:
        partial_assignment = {variables[i]: solution[variables[i]] for i in range(num_assigned)}
    else:
        partial_assignment = {}
    
    return {
        'variables': variables,
        'domains': domains,
        'constraints': constraints,
        'partial_assignment': partial_assignment,
        'full_solution': solution
    }


def solve_csp_simple(variables, domains, constraints):
    """Simple CSP solver to find a valid solution."""
    def is_consistent(assignment, var, value):
        for constraint in constraints:
            if constraint['var1'] in assignment and constraint['var2'] in assignment:
                v1 = assignment[constraint['var1']]
                v2 = assignment[constraint['var2']]
                if not check_constraint(v1, v2, constraint['type']):
                    return False
            elif var == constraint['var1'] and constraint['var2'] in assignment:
                v2 = assignment[constraint['var2']]
                if not check_constraint(value, v2, constraint['type']):
                    return False
            elif var == constraint['var2'] and constraint['var1'] in assignment:
                v1 = assignment[constraint['var1']]
                if not check_constraint(v1, value, constraint['type']):
                    return False
        return True
    
    def backtrack(assignment):
        if len(assignment) == len(variables):
            return assignment
        
        unassigned = [v for v in variables if v not in assignment]
        var = unassigned[0]
        
        for value in domains[var]:
            if is_consistent(assignment, var, value):
                assignment[var] = value
                result = backtrack(assignment)
                if result:
                    return result
                del assignment[var]
        
        return None
    
    return backtrack({})


def check_constraint(val1, val2, ctype):
    """Check if a constraint is satisfied."""
    if ctype == 'neq':
        return val1 != val2
    elif ctype == 'lt':
        return val1 < val2
    elif ctype == 'gt':
        return val1 > val2
    return True


def solve_csp_with_optimization(variables, domains, constraints, partial_assignment, optimization='FC'):
    """Solve CSP using Backtracking with specified optimization.
    
    Args:
        variables: list of variable names
        domains: dict {var: [values]}
        constraints: list of constraint dicts
        partial_assignment: dict {var: value}
        optimization: 'FC' (Forward Checking), 'MRV' (Minimum Remaining Values), or 'AC3'
    
    Returns:
        dict with:
        - solution: dict {var: value} or None
        - steps: list of assignment steps
        - domains_at_each_step: track domain changes
    """
    assignment = copy.deepcopy(partial_assignment)
    current_domains = copy.deepcopy(domains)
    steps = []
    
    # Define helper functions first
    def check_constraint_assignment(var1, val1, var2, val2, constraint):
        """Check if assignment satisfies constraint."""
        if constraint['var1'] == var1 and constraint['var2'] == var2:
            return check_constraint(val1, val2, constraint['type'])
        elif constraint['var1'] == var2 and constraint['var2'] == var1:
            return check_constraint(val2, val1, constraint['type'])
        return True
    
    def forward_check(var, value, domains_copy, constraints, current_assignment):
        """Remove inconsistent values from domains of unassigned variables."""
        for constraint in constraints:
            other_var = None
            if constraint['var1'] == var and constraint['var2'] not in current_assignment:
                other_var = constraint['var2']
            elif constraint['var2'] == var and constraint['var1'] not in current_assignment:
                other_var = constraint['var1']
            
            if other_var and other_var in domains_copy:
                original_domain = domains_copy[other_var][:]
                domains_copy[other_var] = [
                    v for v in domains_copy[other_var]
                    if check_constraint_assignment(var, value, other_var, v, constraint)
                ]
                if not domains_copy[other_var]:
                    return False  # Domain wipeout
        return True
    
    # Apply initial forward checking for partial assignment
    if optimization in ['FC', 'AC3']:
        for var in partial_assignment:
            if not forward_check(var, partial_assignment[var], current_domains, constraints, assignment):
                return {'solution': None, 'steps': [], 'reason': 'Initial assignment inconsistent'}
    
    def select_unassigned_variable():
        """Select next variable to assign based on optimization."""
        unassigned = [v for v in variables if v not in assignment]
        if not unassigned:
            return None
        
        if optimization == 'MRV':
            # Choose variable with smallest domain
            return min(unassigned, key=lambda v: len(current_domains[v]))
        else:
            # Default: first unassigned
            return unassigned[0]
    
    def is_consistent(var, value):
        """Check if value is consistent with current assignment."""
        for constraint in constraints:
            if constraint['var1'] == var and constraint['var2'] in assignment:
                if not check_constraint(value, assignment[constraint['var2']], constraint['type']):
                    return False
            elif constraint['var2'] == var and constraint['var1'] in assignment:
                if not check_constraint(assignment[constraint['var1']], value, constraint['type']):
                    return False
        return True
    
    def backtrack():
        """Backtracking search with optimization."""
        if len(assignment) == len(variables):
            return True
        
        var = select_unassigned_variable()
        if var is None:
            return True
        
        for value in current_domains[var][:]:  # Copy domain
            if is_consistent(var, value):
                assignment[var] = value
                steps.append({
                    'variable': var,
                    'value': value,
                    'domains': copy.deepcopy(current_domains)
                })
                
                # Save domains before forward checking
                saved_domains = copy.deepcopy(current_domains)
                
                # Apply forward checking
                if optimization in ['FC', 'AC3']:
                    if forward_check(var, value, current_domains, constraints, assignment):
                        if backtrack():
                            return True
                    # Restore domains on backtrack
                    current_domains.update(saved_domains)
                else:
                    if backtrack():
                        return True
                
                del assignment[var]
        
        return False
    
    success = backtrack()
    
    return {
        'solution': assignment if success else None,
        'steps': steps,
        'final_domains': current_domains
    }


def generate_csp_backtracking_question(language_code='en', optimization=None):
    """Generate a CSP Backtracking question with specified optimization.
    
    Args:
        language_code: 'en' or 'ro'
        optimization: 'FC', 'MRV', or 'AC3' (random if None)
    
    Returns:
        dict with question data and correct answer
    """
    if optimization is None:
        optimization = random.choice(['FC', 'MRV', 'AC3'])
    
    # Generate CSP problem
    num_vars = random.randint(3, 4)
    domain_size = random.randint(3, 4)
    problem = generate_csp_problem(num_vars, domain_size)
    
    # Solve with specified optimization
    result = solve_csp_with_optimization(
        problem['variables'],
        problem['domains'],
        problem['constraints'],
        problem['partial_assignment'],
        optimization
    )
    
    # Build question text
    if language_code == 'ro':
        question_text = build_question_text_ro(problem, optimization)
        optimization_names = {
            'FC': 'Forward Checking (FC)',
            'MRV': 'Minimum Remaining Values (MRV)',
            'AC3': 'Arc Consistency 3 (AC-3)'
        }
    else:
        question_text = build_question_text_en(problem, optimization)
        optimization_names = {
            'FC': 'Forward Checking (FC)',
            'MRV': 'Minimum Remaining Values (MRV)',
            'AC3': 'Arc Consistency 3 (AC-3)'
        }
    
    # Generate answer options
    correct_solution = result['solution']
    if correct_solution:
        # Only include unassigned variables in answer
        remaining_vars = [v for v in problem['variables'] if v not in problem['partial_assignment']]
        correct_answer_text = ', '.join([f"{v}={correct_solution[v]}" for v in remaining_vars])
    else:
        correct_answer_text = "No solution" if language_code == 'en' else "Fără soluție"
    
    # Generate problem key
    problem_key = f"csp_bt_{optimization.lower()}_{random.randint(1000, 9999)}"
    
    return {
        'problem_key': problem_key,
        'question_text': question_text,
        'optimization': optimization,
        'optimization_name': optimization_names[optimization],
        'problem_data': problem,
        'correct_answer': correct_answer_text,
        'solution_steps': result['steps'],
        'algorithm_result': result
    }


def build_question_text_ro(problem, optimization):
    """Build Romanian question text."""
    opt_names = {
        'FC': 'Forward Checking (FC)',
        'MRV': 'Minimum Remaining Values (MRV)',
        'AC3': 'Arc Consistency 3 (AC-3)'
    }
    
    text = f"**Problemă CSP cu Backtracking și optimizarea {opt_names[optimization]}**\n\n"
    text += f"**Variabile:** {', '.join(problem['variables'])}\n\n"
    
    text += "**Domenii:**\n"
    for var, domain in problem['domains'].items():
        text += f"- {var}: {{{', '.join(map(str, domain))}}}\n"
    
    text += "\n**Constrângeri:**\n"
    constraint_text_map = {'neq': '≠', 'lt': '<', 'gt': '>'}
    for constraint in problem['constraints']:
        symbol = constraint_text_map.get(constraint['type'], '?')
        text += f"- {constraint['var1']} {symbol} {constraint['var2']}\n"
    
    if problem['partial_assignment']:
        text += "\n**Asignare parțială:**\n"
        for var, val in problem['partial_assignment'].items():
            text += f"- {var} = {val}\n"
    else:
        text += "\n**Asignare parțială:** (goală)\n"
    
    text += f"\n**Întrebare:** Care va fi asignarea variabilelor rămase utilizând algoritmul Backtracking cu optimizarea **{opt_names[optimization]}**?"
    
    return text


def build_question_text_en(problem, optimization):
    """Build English question text."""
    opt_names = {
        'FC': 'Forward Checking (FC)',
        'MRV': 'Minimum Remaining Values (MRV)',
        'AC3': 'Arc Consistency 3 (AC-3)'
    }
    
    text = f"**CSP Problem with Backtracking and {opt_names[optimization]} optimization**\n\n"
    text += f"**Variables:** {', '.join(problem['variables'])}\n\n"
    
    text += "**Domains:**\n"
    for var, domain in problem['domains'].items():
        text += f"- {var}: {{{', '.join(map(str, domain))}}}\n"
    
    text += "\n**Constraints:**\n"
    constraint_text_map = {'neq': '≠', 'lt': '<', 'gt': '>'}
    for constraint in problem['constraints']:
        symbol = constraint_text_map.get(constraint['type'], '?')
        text += f"- {constraint['var1']} {symbol} {constraint['var2']}\n"
    
    if problem['partial_assignment']:
        text += "\n**Partial Assignment:**\n"
        for var, val in problem['partial_assignment'].items():
            text += f"- {var} = {val}\n"
    else:
        text += "\n**Partial Assignment:** (empty)\n"
    
    text += f"\n**Question:** What will be the assignment of the remaining variables using Backtracking algorithm with **{opt_names[optimization]}** optimization?"
    
    return text


def evaluate_csp_answer(problem_data, algorithm_result, user_answer, user_explanation, problem_key, lang='en'):
    """Evaluate user's CSP answer.
    
    Args:
        problem_data: original problem dict
        algorithm_result: result from solve_csp_with_optimization
        user_answer: user's answer string (e.g., "X2=3, X3=1")
        user_explanation: user's explanation text
        problem_key: problem identifier
        lang: language code
    
    Returns:
        dict with evaluation results
    """
    correct_solution = algorithm_result['solution']
    
    # Parse user answer
    user_assignment = parse_user_assignment(user_answer)
    
    # Check if user assignment matches correct solution for remaining variables
    is_correct = False
    remaining_vars = [v for v in problem_data['variables'] if v not in problem_data['partial_assignment']]
    
    if correct_solution and user_assignment:
        is_correct = all(
            user_assignment.get(var) == correct_solution.get(var)
            for var in remaining_vars
        )
    elif not correct_solution and ('no solution' in user_answer.lower() or 'fără soluție' in user_answer.lower()):
        is_correct = True
    
    # Generate golden explanation
    if lang == 'ro':
        if correct_solution:
            golden_explanation = f"Algoritmul Backtracking cu optimizarea specificată găsește soluția: "
            golden_explanation += ', '.join([f"{v}={correct_solution[v]}" for v in remaining_vars])
            golden_explanation += f". Această soluție respectă toate constrângerile și este găsită eficient datorită optimizării aplicate."
        else:
            golden_explanation = "Problema nu are soluție. Backtracking-ul explorează toate posibilitățile și nu găsește nicio asignare care să satisfacă toate constrângerile."
    else:
        if correct_solution:
            golden_explanation = f"The Backtracking algorithm with the specified optimization finds the solution: "
            golden_explanation += ', '.join([f"{v}={correct_solution[v]}" for v in remaining_vars])
            golden_explanation += f". This solution satisfies all constraints and is found efficiently due to the applied optimization."
        else:
            golden_explanation = "The problem has no solution. Backtracking explores all possibilities and finds no assignment that satisfies all constraints."
    
    # Calculate score
    score_result = calculate_dynamic_score(
        is_correct_choice=is_correct,
        user_explanation=user_explanation,
        golden_explanation=golden_explanation,
        problem_key=problem_key,
        lang=lang
    )
    score_percent, detailed_breakdown = score_result
    
    # Build correct answer text
    if correct_solution:
        correct_answer_text = ', '.join([f"{v}={correct_solution[v]}" for v in remaining_vars])
    else:
        correct_answer_text = "No solution" if lang == 'en' else "Fără soluție"
    
    return {
        'is_correct': is_correct,
        'score_percent': score_percent,
        'score_breakdown': detailed_breakdown,
        'correct_answer': correct_answer_text,
        'golden_explanation': golden_explanation,
        'user_assignment': user_assignment,
        'expected_assignment': {v: correct_solution[v] for v in remaining_vars} if correct_solution else None
    }


def parse_user_assignment(answer_text):
    """Parse user's assignment string (e.g., 'X2=3, X3=1') into dict."""
    assignment = {}
    if not answer_text or answer_text.lower() in ['no solution', 'fără soluție', 'none']:
        return None
    
    # Split by comma and parse each assignment
    parts = answer_text.replace(' ', '').split(',')
    for part in parts:
        if '=' in part:
            var, val = part.split('=')
            try:
                assignment[var] = int(val)
            except ValueError:
                continue
    
    return assignment if assignment else None
