"""
Service for generating varied questions from 1500+ question bank.
Supports diverse, non-repetitive question generation across multiple categories.
Bilingual support (English + Romanian).
"""

import random
from app.models import db, ProblemType

# Diverse question templates for each category (BILINGUAL)
TEMPLATES = {
    "en": {
        "search": [
            "For the '{problem}' problem with {constraint}, which search strategy is most appropriate?",
            "Given a {problem} scenario involving {example}, what is the optimal solving approach?",
            "In a {problem} context where {constraint}, which algorithm provides the best balance?",
            "Consider a {problem} with {example}. What search method minimizes {metric}?",
            "The {problem} with {constraint} is best solved using which technique?",
            "A variant of {problem} requires {example}. Which strategy applies?",
            "For {problem} instances like {example}, why is {metric} critical?",
            "Analyze {problem} with the constraint '{constraint}'. Propose a suitable strategy.",
            "In the {problem}, when {example}, which heuristic is admissible?",
            "The {problem} domain, particularly with {constraint}, favors which approach?",
            "Develop a solution for {problem} considering {constraint}. Which approach?",
            "When solving {problem} with {example}, what is the computational complexity?",
            "The {problem} benefits from {metric} optimization. Explain using {constraint}.",
        ],
        "game_theory": [
            "In a {game_type} where {scenario}, which game-tree strategy applies?",
            "Consider {scenario} in {game_type}. Which algorithm balances optimality and efficiency?",
            "For {game_type} with {feature}, explain why {strategy} is superior.",
            "In {game_type}, when {scenario}, what pruning strategy reduces complexity?",
            "The {game_type} scenario with {feature} requires which algorithmic approach?",
            "Analyze {game_type} where {scenario}. Why is {strategy} optimal?",
            "In adversarial search for {game_type}, {feature} suggests which method?",
            "For {game_type} instances like {scenario}, which heuristic evaluates positions?",
            "Consider {game_type}. When {scenario}, propose the most efficient decision mechanism.",
            "The {game_type} with {feature} is best explored using which search variant?",
            "Design a game tree evaluation for {game_type} considering {scenario}.",
            "How does {strategy} improve performance in {game_type} with {feature}?",
        ],
        "csp": [
            "Formalize the {problem} scenario with {constraint} as a CSP problem.",
            "In {problem} with {variables}, which consistency algorithm is most efficient?",
            "For {problem} where {constraint}, apply {algorithm} and identify domain reductions.",
            "Consider a {problem} instance: {example}. How does {algorithm} prune the search space?",
            "The {problem} with {feature} involves {variables}. Propose an ordering heuristic.",
            "In {problem}, when {constraint}, what inference technique guarantees solution existence?",
            "Analyze {problem} with constraints '{constraint}'. Apply {algorithm} step-by-step.",
            "For {problem} requiring {feature}, compare {algorithm} and backtracking complexity.",
            "The {problem} scenario with {variables} is best solved using which CSP technique?",
        ],
    },
    "ro": {
        "search": [
            "Pentru problema '{problem}' cu {constraint}, care strategie de căutare este cea mai potrivită?",
            "Dat fiind un scenariu {problem} implicând {example}, care este abordarea optimă de rezolvare?",
            "Într-un context {problem} unde {constraint}, care algoritm oferă cel mai bun echilibru?",
            "Luați în considerare un {problem} cu {example}. Ce metodă de căutare minimizează {metric}?",
            "Problema {problem} cu {constraint} se rezolvă cel mai bine folosind care tehnică?",
            "O variantă a {problem} necesită {example}. Care strategie se aplică?",
            "Pentru instanțe {problem} ca {example}, de ce este {metric} critic?",
            "Analizați {problem} cu constrângerea '{constraint}'. Propuneți o strategie potrivită.",
            "În {problem}, când {example}, care euristică este admisibilă?",
            "Domeniul {problem}, în special cu {constraint}, favorizează care abordare?",
            "Elaborați o soluție pentru {problem} ținând cont de {constraint}. Care abordare?",
            "La rezolvarea {problem} cu {example}, care este complexitatea computațională?",
            "Problema {problem} beneficiază de optimizarea {metric}. Explicați folosind {constraint}.",
        ],
        "game_theory": [
            "Într-un {game_type} unde {scenario}, care strategie de arbore de joc se aplică?",
            "Luați în considerare {scenario} în {game_type}. Care algoritm echilibrează optimalitatea și eficiența?",
            "Pentru {game_type} cu {feature}, explicați de ce {strategy} este superior.",
            "În {game_type}, când {scenario}, ce strategie de tăiere reduce complexitatea?",
            "Scenariul {game_type} cu {feature} necesită care abordare algoritmică?",
            "Analizați {game_type} unde {scenario}. De ce este {strategy} optim?",
            "În căutarea adversarială pentru {game_type}, {feature} sugerează care metodă?",
            "Pentru instanțe {game_type} ca {scenario}, care euristică evaluează pozițiile?",
            "Luați în considerare {game_type}. Când {scenario}, propuneți mecanismul de decizie cel mai eficient.",
            "Jocul {game_type} cu {feature} se explorează cel mai bine folosind care variantă de căutare?",
            "Proiectați o evaluare a arborelui de joc pentru {game_type} ținând cont de {scenario}.",
            "Cum îmbunătățește {strategy} performanța în {game_type} cu {feature}?",
        ],
        "csp": [
            "Formalizați scenariul {problem} cu {constraint} ca problemă CSP.",
            "În {problem} cu {variables}, care algoritm de consistență este cel mai eficient?",
            "Pentru {problem} unde {constraint}, aplicați {algorithm} și identificați reducerile de domeniu.",
            "Luați în considerare o instanță {problem}: {example}. Cum {algorithm} taie spațiul de căutare?",
            "Problema {problem} cu {feature} implică {variables}. Propuneți o euristică de ordonare.",
            "În {problem}, când {constraint}, ce tehnică de inferență garantează existența soluției?",
            "Analizați {problem} cu constrângerile '{constraint}'. Aplicați {algorithm} pas cu pas.",
            "Pentru {problem} care necesită {feature}, comparați complexitatea {algorithm} și backtracking.",
            "Scenariul {problem} cu {variables} se rezolvă cel mai bine folosind care tehnică CSP?",
        ],
    }
}

# Diverse question templates for each category (FOR BACKWARD COMPATIBILITY)
SEARCH_QUESTIONS_BANK = TEMPLATES["en"]["search"]
GAME_THEORY_QUESTIONS_BANK = TEMPLATES["en"]["game_theory"]
CSP_QUESTIONS_BANK = TEMPLATES["en"]["csp"]

# Data pools for variation (BILINGUAL)
DATA_POOLS = {
    "en": {
        "search_problems": [
            "N-Queens", "Knight's Tour", "Tower of Hanoi", "Graph Coloring", 
            "Truck Loading", "Puzzle Solving", "Pathfinding", "Maze Navigation"
        ],
        "search_constraints": [
            "large state space (>10^6 states)", "real-time constraints (< 1 second)",
            "memory limitations (< 1 GB)", "no admissible heuristic available",
            "exponential branching factor", "deeply nested state hierarchy",
            "multiple goal states", "cyclic state transitions"
        ],
        "search_examples": [
            "8x8 board with 8 queens", "10x10 board with 10 queens", "5-peg Hanoi with 12 disks",
            "map of 15 countries with 4 colors", "graph with 50 vertices and 100 edges",
            "truck capacity 500kg with 30 items", "maze 100x100 grid with 40% walls",
            "traveling salesman with 50 cities"
        ],
        "search_metrics": ["solution time", "path length", "memory usage", "state expansions"],
        
        "game_types": [
            "tic-tac-toe", "chess", "checkers", "othello", "connect-four", "go", "poker", "nim"
        ],
        "game_scenarios": [
            "both players play optimally", "MAX moves first at depth 4", "MIN player has limited look-ahead",
            "game state involves 3 pieces", "branching factor is 2-5", "average depth is 8-10 moves",
            "terminal nodes have clear values", "middle game position with 15+ moves"
        ],
        "game_features": [
            "zero-sum payoff matrix", "perfect information available", "deterministic transitions",
            "branching factor 3-7", "search depth 6-12", "symmetrical game tree", "asymmetrical payoffs"
        ],
        "game_strategies": ["Minimax", "Alpha-Beta Pruning", "Transposition Table", "Move Ordering"],
        
        "csp_problems": [
            "Scheduling", "Graph Coloring", "Sudoku", "N-Queens", "Map Coloring",
            "Resource Allocation", "Timetabling", "Circuit Design"
        ],
        "csp_constraints": [
            "no two adjacent variables same value", "sum of variables equals target",
            "all variables must have different values", "variable ordering affects performance",
            "domain consistency required", "arc consistency before search"
        ],
        "csp_variables": [
            "4 variables, domain size 3", "8 variables, domain size 4", "6 variables with binary constraints",
            "10 variables with n-ary constraints", "5 highly connected variables", "8 loosely connected variables"
        ],
        "csp_algorithms": ["AC-3", "Backtracking", "Forward Checking", "Constraint Propagation"],
    },
    "ro": {
        "search_problems": [
            "N-Regine", "Turul Calului", "Hanoi", "Colorarea Grafurilor", 
            "Încărcarea Camionului", "Rezolvare Puzzle", "Găsire Cale", "Navigare Labirint"
        ],
        "search_constraints": [
            "spațiu de stare mare (>10^6 stări)", "constrângeri în timp real (< 1 secundă)",
            "limitări de memorie (< 1 GB)", "nicio euristică admisibilă disponibilă",
            "factor de ramificare exponențial", "ierarhie de stare profundă",
            "stări obiectiv multiple", "tranziții de stare ciclice"
        ],
        "search_examples": [
            "tablă 8x8 cu 8 regine", "tablă 10x10 cu 10 regine", "Hanoi 5-piulese cu 12 discuri",
            "hartă 15 țări cu 4 culori", "graf 50 vârfuri și 100 muchii",
            "capacitate camion 500kg cu 30 articole", "labirint 100x100 cu 40% pereți",
            "vânzător ambulant cu 50 orașe"
        ],
        "search_metrics": ["timp de soluție", "lungime cale", "utilizare memorie", "expansiuni de stare"],
        
        "game_types": [
            "tic-tac-toe", "șah", "dame", "othello", "patru-în-rând", "go", "poker", "nim"
        ],
        "game_scenarios": [
            "ambii jucători joacă optim", "MAX se mută primul la adâncime 4", "jucător MIN cu privire limitată",
            "stare de joc implică 3 piese", "factor de ramificare este 2-5", "adâncime medie 8-10 mutări",
            "noduri terminale au valori clare", "poziție de joc cu 15+ mutări"
        ],
        "game_features": [
            "matrice de profit zero-sum", "informație perfectă disponibilă", "tranziții deterministe",
            "factor de ramificare 3-7", "adâncime de căutare 6-12", "arbore de joc simetric", "profitări asimetrice"
        ],
        "game_strategies": ["Minimax", "Tăiere Alpha-Beta", "Tabel Transpuneri", "Ordonare Mutări"],
        
        "csp_problems": [
            "Planificare", "Colorare Grafuri", "Sudoku", "N-Regine", "Colorare Hartă",
            "Alocare Resurse", "Planificare Orar", "Proiectare Circuit"
        ],
        "csp_constraints": [
            "nicio două variabile adiacente aceeași valoare", "suma variabilelor egal țintă",
            "toate variabilele trebuie valori diferite", "ordonare variabile afectează performanța",
            "consistență domeniu necesară", "consistență arc înainte de căutare"
        ],
        "csp_variables": [
            "4 variabile, dimensiune domeniu 3", "8 variabile, dimensiune domeniu 4", "6 variabile cu constrângeri binare",
            "10 variabile cu constrângeri n-are", "5 variabile foarte conectate", "8 variabile slab conectate"
        ],
        "csp_algorithms": ["AC-3", "Backtracking", "Verificare Înainte", "Propagare Constrângere"],
    }
}

def generate_diverse_search_question(language_code: str = "en"):
    """Generate a diverse search problem question in specified language."""
    # Ensure language_code is valid
    if language_code not in ["en", "ro"]:
        language_code = "en"
    
    # Select template and data pools in the requested language
    template = random.choice(TEMPLATES[language_code]["search"])
    pools = DATA_POOLS[language_code]
    
    problem = random.choice(pools["search_problems"])
    constraint = random.choice(pools["search_constraints"])
    example = random.choice(pools["search_examples"])
    metric = random.choice(pools["search_metrics"])
    
    try:
        question = template.format(
            problem=problem,
            constraint=constraint,
            example=example,
            metric=metric
        )
    except KeyError:
        # If template doesn't use all params, try with subset
        question = template.format(
            problem=problem,
            constraint=constraint,
            example=example
        )
    
    # Generate mock choices for display (legacy support)
    # For Romanian, translate the strategy names
    if language_code == "ro":
        strategies_list = [
            {"key": "backtracking", "name": "Backtracking"},
            {"key": "a_star", "name": "Căutare A*"},
            {"key": "greedy_bfs", "name": "Greedy Best-First"},
            {"key": "recursive", "name": "Algoritm Recursiv"},
        ]
    else:
        strategies_list = [
            {"key": "backtracking", "name": "Backtracking"},
            {"key": "a_star", "name": "A* Search"},
            {"key": "greedy_bfs", "name": "Greedy Best-First"},
            {"key": "recursive", "name": "Recursive Algorithm"},
        ]
    
    choices = random.sample(strategies_list, 3)
    random.shuffle(choices)
    
    return {
        "question": question,
        "category": "search",
        "difficulty": random.choice(["beginner", "intermediate", "advanced"]),
        "variation_id": random.randint(1, 1000),
        "choices": choices,  # For legacy frontend support
        "problem_key": f"search_{random.randint(1000, 9999)}",  # For legacy frontend support
    }

def generate_diverse_game_theory_question(language_code: str = "en"):
    """Generate a diverse game theory question in specified language."""
    # Ensure language_code is valid
    if language_code not in ["en", "ro"]:
        language_code = "en"
    
    # Select template and data pools in the requested language
    template = random.choice(TEMPLATES[language_code]["game_theory"])
    pools = DATA_POOLS[language_code]
    
    game_type = random.choice(pools["game_types"])
    scenario = random.choice(pools["game_scenarios"])
    feature = random.choice(pools["game_features"])
    strategy = random.choice(pools["game_strategies"])
    
    try:
        question = template.format(
            game_type=game_type,
            scenario=scenario,
            feature=feature,
            strategy=strategy
        )
    except KeyError:
        question = template.format(
            game_type=game_type,
            scenario=scenario,
            feature=feature
        )
    
    # Generate mock choices for display (legacy support)
    # For Romanian, translate the strategy names
    if language_code == "ro":
        strategies_list = [
            {"key": "minimax", "name": "Minimax"},
            {"key": "alpha_beta", "name": "Tăiere Alpha-Beta"},
            {"key": "transposition", "name": "Tabel Transpuneri"},
            {"key": "move_ordering", "name": "Ordonare Mutări"},
        ]
    else:
        strategies_list = [
            {"key": "minimax", "name": "Minimax"},
            {"key": "alpha_beta", "name": "Alpha-Beta Pruning"},
            {"key": "transposition", "name": "Transposition Table"},
            {"key": "move_ordering", "name": "Move Ordering"},
        ]
    
    choices = random.sample(strategies_list, 3)
    random.shuffle(choices)
    
    return {
        "question": question,
        "category": "game_theory",
        "difficulty": random.choice(["intermediate", "advanced"]),
        "variation_id": random.randint(1001, 2000),
        "choices": choices,  # For legacy frontend support
        "problem_key": f"game_theory_{random.randint(1000, 9999)}",  # For legacy frontend support
    }

def generate_diverse_csp_question(language_code: str = "en"):
    """Generate a diverse CSP question in specified language."""
    # Ensure language_code is valid
    if language_code not in ["en", "ro"]:
        language_code = "en"
    
    # Select template and data pools in the requested language
    template = random.choice(TEMPLATES[language_code]["csp"])
    pools = DATA_POOLS[language_code]
    
    problem = random.choice(pools["csp_problems"])
    constraint = random.choice(pools["csp_constraints"])
    variables = random.choice(pools["csp_variables"])
    algorithm = random.choice(pools["csp_algorithms"])
    
    try:
        question = template.format(
            problem=problem,
            constraint=constraint,
            variables=variables,
            algorithm=algorithm,
            example=f"{problem} instance",
            feature="complexity"
        )
    except KeyError:
        question = template.format(
            problem=problem,
            constraint=constraint,
            variables=variables,
            algorithm=algorithm
        )
    
    # Generate mock choices for display (legacy support)
    # For Romanian, translate the algorithm names
    if language_code == "ro":
        strategies_list = [
            {"key": "ac3", "name": "AC-3"},
            {"key": "backtracking", "name": "Backtracking"},
            {"key": "forward_checking", "name": "Verificare Înainte"},
            {"key": "constraint_prop", "name": "Propagare Constrângere"},
        ]
    else:
        strategies_list = [
            {"key": "ac3", "name": "AC-3"},
            {"key": "backtracking", "name": "Backtracking"},
            {"key": "forward_checking", "name": "Forward Checking"},
            {"key": "constraint_prop", "name": "Constraint Propagation"},
        ]
    
    choices = random.sample(strategies_list, 3)
    random.shuffle(choices)
    
    return {
        "question": question,
        "category": "csp",
        "difficulty": random.choice(["intermediate", "advanced"]),
        "variation_id": random.randint(2001, 3000),
        "choices": choices,  # For legacy frontend support
        "problem_key": f"csp_{random.randint(1000, 9999)}",  # For legacy frontend support
    }

def generate_varied_question(category: str = None, language_code: str = "en"):
    """
    Generate a varied question from one of the 1500+ question variations.
    Each call produces a different variation!
    """
    if category is None:
        category = random.choice(["search", "game_theory", "csp"])
    
    if category == "search":
        return generate_diverse_search_question(language_code)
    elif category == "game_theory":
        return generate_diverse_game_theory_question(language_code)
    elif category == "csp":
        return generate_diverse_csp_question(language_code)
    else:
        return generate_diverse_search_question(language_code)
