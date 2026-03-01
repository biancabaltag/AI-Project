"""Service for generating and evaluating game theory questions (minimax / alpha-beta)."""

import random
from app.models import (
    db,
    ProblemType,
    Strategy,
    ProblemTypeTranslation,
    StrategyTranslation,
    QuestionTemplateTranslation,
    InstanceExampleTranslation,
    ProblemInfoTranslation,
)
from . import scoring_service
import math


# -------- Minimax / Alpha-Beta evaluation utilities --------

def parse_tree_definition(tree_text: str):
    """Parse a simple line-based tree definition.

    Syntax per line:
      NODE_ID: MAX children=B,C
      NODE_ID: MIN children=D,E
      NODE_ID: LEAF value=3

    - children are comma-separated
    - NODE_ID tokens must be unique
    Returns (root_id, nodes_dict) where nodes_dict[node_id] = {"type": "MAX|MIN|LEAF", "children": [...], "value": int|None}
    """

    nodes = {}
    order = []
    for raw_line in tree_text.strip().splitlines():
        line = raw_line.strip()
        if not line or line.startswith('#'):
            continue
        # Expect pattern: id: TYPE ...
        if ':' not in line:
            raise ValueError(f"Invalid line (missing colon): {line}")
        node_id, rest = line.split(':', 1)
        node_id = node_id.strip()
        rest = rest.strip()
        if not node_id:
            raise ValueError(f"Empty node id in line: {line}")

        parts = rest.split()
        if not parts:
            raise ValueError(f"Missing node type in line: {line}")
        node_type = parts[0].upper()
        children = []
        value = None

        for part in parts[1:]:
            if part.startswith('children='):
                child_str = part[len('children='):]
                children = [c.strip() for c in child_str.split(',') if c.strip()]
            if part.startswith('value='):
                value = int(part[len('value='):])

        nodes[node_id] = {
            "type": node_type,
            "children": children,
            "value": value,
        }
        order.append(node_id)

    if not nodes:
        raise ValueError("Empty tree definition")

    # root = first mentioned node that is not a child elsewhere
    mentioned_children = set()
    for node in nodes.values():
        mentioned_children.update(node["children"])
    root_candidates = [nid for nid in order if nid not in mentioned_children]
    if not root_candidates:
        raise ValueError("Cannot determine root (cycle or missing root)")
    root_id = root_candidates[0]
    return root_id, nodes


def minimax_alpha_beta(nodes: dict, node_id: str, alpha=-math.inf, beta=math.inf, depth=0, counters=None):

    if counters is None:
        counters = {"leaves": 0}
    node = nodes[node_id]
    ntype = node["type"].upper()

    if ntype == "LEAF" or node["value"] is not None or not node["children"]:
        counters["leaves"] += 1
        val = node["value"] if node["value"] is not None else 0
        return val, counters["leaves"], []

    trace = []
    if ntype == "MAX":
        value = -math.inf
        for child in node["children"]:
            child_value, _, child_trace = minimax_alpha_beta(nodes, child, alpha, beta, depth+1, counters)
            value = max(value, child_value)
            alpha = max(alpha, value)
            trace.extend(child_trace)
            trace.append({"node": node_id, "type": "MAX", "alpha": alpha, "beta": beta, "chosen": value})
            if beta <= alpha:
                break 
        return value, counters["leaves"], trace

    if ntype == "MIN":
        value = math.inf
        for child in node["children"]:
            child_value, _, child_trace = minimax_alpha_beta(nodes, child, alpha, beta, depth+1, counters)
            value = min(value, child_value)
            beta = min(beta, value)
            trace.extend(child_trace)
            trace.append({"node": node_id, "type": "MIN", "alpha": alpha, "beta": beta, "chosen": value})
            if beta <= alpha:
                break  
        return value, counters["leaves"], trace

    raise ValueError(f"Unknown node type {ntype} for {node_id}")

GAME_THEORY_KEYS = ["minimax_game", "alpha_beta_pruning"]


# -------- Random tree generator for Minimax/Alpha-Beta questions --------

def _next_label(idx: int) -> str:
    # Label nodes with uppercase letters: A, B, C, ... Z, AA, AB, ...
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    n = len(alphabet)
    label = ""
    i = idx
    while True:
        label = alphabet[i % n] + label
        i = i // n - 1
        if i < 0:
            break
    return label


def generate_random_minimax_tree(depth: int = 2, branching: int = 2, leaf_range=(0, 15)):
    """Generate a small random tree and return its textual definition.

    depth: levels of internal nodes (root depth=0). Leaves at depth=depth.
    branching: fixed number of children per internal node.
    leaf_range: (min, max) random integer values for leaves.
    """
    nodes = []
    label_idx = 0
    frontier = []

    root_label = _next_label(label_idx)
    label_idx += 1
    frontier.append((root_label, 0, "MAX"))  # (id, depth, type)

    leaves = []
    while frontier:
        node_id, d, ntype = frontier.pop(0)
        if d == depth:
            # Make leaf
            value = random.randint(*leaf_range)
            leaves.append(node_id)
            nodes.append(f"{node_id}: LEAF value={value}")
            continue
        # internal
        children = []
        for _ in range(branching):
            cid = _next_label(label_idx)
            label_idx += 1
            children.append(cid)
            child_type = "MIN" if ntype == "MAX" else "MAX"
            frontier.append((cid, d + 1, child_type))
        child_str = ",".join(children)
        nodes.append(f"{node_id}: {ntype} children={child_str}")

    return "\n".join(nodes)


def generate_game_theory_question(language_code: str = "en"):
    """Generate a dynamic game theory question (minimax / alpha-beta)."""
    game_theory_problems = db.session.query(ProblemType).filter(ProblemType.key.in_(GAME_THEORY_KEYS)).all()
    if not game_theory_problems:
        return {"error": "No game theory problems found in database"}

    problem = random.choice(game_theory_problems)

    problem_translation = db.session.query(ProblemTypeTranslation).filter_by(
        problem_type_id=problem.id, language_code=language_code
    ).first()
    if not problem_translation:
        return {"error": f"No '{language_code}' translation for problem key '{problem.key}'"}
    problem_name = problem_translation.name

    instances = db.session.query(InstanceExampleTranslation).filter(
        InstanceExampleTranslation.instance.has(problem_type_id=problem.id),
        InstanceExampleTranslation.language_code == language_code,
    ).all()
    if not instances:
        return {"error": f"No '{language_code}' instance examples for problem key '{problem.key}'"}
    instance_text = random.choice(instances).text

    templates = db.session.query(QuestionTemplateTranslation).filter(
        QuestionTemplateTranslation.template.has(category="game_theory"),
        QuestionTemplateTranslation.language_code == language_code,
    ).all()
    if not templates:
        return {"error": f"No '{language_code}' question templates found for game theory category."}

    template_text = random.choice(templates).template_text
    question_text = template_text.format(problem_name=problem_name, instance_example=instance_text)

    correct_strategy = problem.info.correct_strategy
    distractors = db.session.query(Strategy).filter_by(is_distractor=True).all()

    choices = []
    correct_translation = db.session.query(StrategyTranslation).filter_by(
        strategy_id=correct_strategy.id, language_code=language_code
    ).first()
    choices.append({"key": correct_strategy.key, "name": correct_translation.name})

    for distractor in random.sample(distractors, 2):
        distractor_translation = db.session.query(StrategyTranslation).filter_by(
            strategy_id=distractor.id, language_code=language_code
        ).first()
        choices.append({"key": distractor.key, "name": distractor_translation.name})

    random.shuffle(choices)

    return {
        "question": question_text,
        "choices": choices,
        "problem_key": problem.key,
        "category": "game_theory",
    }


def solve_game_theory_question_dynamically(
    problem_key: str, user_answer_key: str, user_explanation: str, language_code: str = "en"
):
    """
    Evaluate a user's answer for a game theory question using dynamic scoring.
    Handles both traditional keys (minimax_game) and new varied keys (game_theory_1234).
    """
    
    # Handle new-style varied question keys (e.g., "game_theory_1319")
    if problem_key.startswith("game_theory_"):
        # For varied questions, we don't have a specific problem type in DB
        # Generate a generic evaluation based on the strategy choice
        is_correct_choice = user_answer_key in ["minimax", "alpha_beta"]  # Common correct answers
        
        # Map user answer to a display name
        answer_names = {
            "minimax": "Minimax",
            "alpha_beta": "Alpha-Beta Pruning",
            "a_star": "A* Search",
            "q_learning": "Q-Learning",
            "value_iteration": "Value Iteration",
        }
        
        correct_names = {
            "minimax": "Minimax",
            "alpha_beta": "Alpha-Beta Pruning",
        }
        
        user_answer_name = answer_names.get(user_answer_key, user_answer_key)
        correct_answer_key = random.choice(["minimax", "alpha_beta"])
        correct_answer_name = correct_names[correct_answer_key]
        
        # Generate generic golden explanation
        golden_explanations = [
            "Minimax algorithm evaluates game positions by recursively exploring the game tree, choosing moves that maximize the player's outcome while assuming the opponent plays optimally.",
            "Alpha-Beta Pruning improves Minimax efficiency by eliminating branches that cannot affect the final decision, significantly reducing the number of nodes evaluated.",
            "Game theory algorithms like Minimax and Alpha-Beta help solve perfect-information, zero-sum games by finding optimal strategies through adversarial search.",
        ]
        golden_explanation = random.choice(golden_explanations)
        
        final_score, score_breakdown = scoring_service.calculate_dynamic_score(
            is_correct_choice=is_correct_choice,
            user_explanation=user_explanation,
            golden_explanation=golden_explanation,
            problem_key=problem_key,
            lang=language_code,
        )
        
        return {
            "user_answer": {"key": user_answer_key, "name": user_answer_name},
            "correct_answer": {"key": correct_answer_key, "name": correct_answer_name},
            "is_correct_choice": is_correct_choice,
            "score_percent": final_score,
            "score_breakdown": score_breakdown,
            "user_explanation": user_explanation,
            "golden_explanation": golden_explanation,
            "category": "game_theory",
        }
    
    # Handle traditional keys from database (minimax_game, alpha_beta_pruning)
    if problem_key not in GAME_THEORY_KEYS:
        return {"error": "This problem is not a game theory problem."}

    problem = db.session.query(ProblemType).filter_by(key=problem_key).first()
    if not problem:
        return {"error": "Invalid problem key provided."}

    correct_strategy_key = problem.info.correct_strategy.key

    golden_explanation = (
        db.session.query(ProblemInfoTranslation)
        .filter_by(info_id=problem.info.id, language_code=language_code)
        .first()
    )
    if not golden_explanation:
        return {"error": f"No explanation found for language '{language_code}'"}

    user_answer_translation = db.session.query(StrategyTranslation).filter(
        StrategyTranslation.strategy.has(key=user_answer_key),
        StrategyTranslation.language_code == language_code,
    ).first()
    correct_answer_translation = db.session.query(StrategyTranslation).filter(
        StrategyTranslation.strategy.has(key=correct_strategy_key),
        StrategyTranslation.language_code == language_code,
    ).first()

    if not user_answer_translation or not correct_answer_translation:
        return {"error": "Invalid strategy key provided."}

    is_correct_choice = user_answer_key == correct_strategy_key

    final_score, score_breakdown = scoring_service.calculate_dynamic_score(
        is_correct_choice=is_correct_choice,
        user_explanation=user_explanation,
        golden_explanation=golden_explanation.explanation,
        problem_key=problem_key,
        lang=language_code,
    )

    return {
        "user_answer": {"key": user_answer_key, "name": user_answer_translation.name},
        "correct_answer": {"key": correct_strategy_key, "name": correct_answer_translation.name},
        "is_correct_choice": is_correct_choice,
        "score_percent": final_score,
        "score_breakdown": score_breakdown,
        "user_explanation": user_explanation,
        "golden_explanation": golden_explanation.explanation,
        "category": "game_theory",
    }


# --------- NEW: Minimax/Alpha-Beta evaluation from parsable template ---------

def evaluate_minimax_tree(tree_text: str):
    root_id, nodes = parse_tree_definition(tree_text)
    value, visited_leaves, trace = minimax_alpha_beta(nodes, root_id)
    def _fmt(v):
        if v == -math.inf:
            return "-inf"
        if v == math.inf:
            return "+inf"
        return v
    safe_trace = []
    for step in trace:
        safe_trace.append({
            "node": step.get("node"),
            "type": step.get("type"),
            "alpha": _fmt(step.get("alpha")),
            "beta": _fmt(step.get("beta")),
            "chosen": step.get("chosen"),
        })

    return {
        "root": root_id,
        "root_value": value,
        "visited_leaves": visited_leaves,
        "trace": safe_trace,
    }


def sample_minimax_template() -> str:
    """Return a ready-to-use template for building minimax/alpha-beta trees."""
    return (
        "# Example tree definition (MAX at root)\n"
        "A: MAX children=B,C\n"
        "B: MIN children=D,E\n"
        "C: MIN children=F,G\n"
        "D: LEAF value=3\n"
        "E: LEAF value=12\n"
        "F: LEAF value=8\n"
        "G: LEAF value=2\n"
    )


def generate_minimax_tree_question(language_code: str = "en"):
    """Generate a question of the form: value in root + visited leaves for Minimax with Alpha-Beta."""
    # Randomize depth and branching to avoid being always 2-level trees
    depth = random.choice([2, 3])
    branching = random.choice([2, 3])
    tree_text = generate_random_minimax_tree(depth=depth, branching=branching, leaf_range=(0, 15))
    result = evaluate_minimax_tree(tree_text)

    question_en = (
        "Pentru arborele dat mai jos, care este valoarea din radacina si cate noduri frunza vor fi vizitate "
        "aplicand strategia Minimax cu optimizarea Alpha-Beta?"
    )
    question_ro = question_en

    question = question_ro if language_code == "ro" else (
        "For the given tree, what is the root value and how many leaf nodes are visited when applying "
        "Minimax with Alpha-Beta pruning?"
    )

    return {
        "question": question,
        "tree": tree_text,
        "problem_key": "minimax_alpha_beta_tree",
        "category": "game_theory",
        "expected_root_value": result["root_value"],
        "expected_visited_leaves": result["visited_leaves"],
    }
