"""Service for generating and evaluating Nash Equilibrium questions."""

import random
from app.services.scoring_service import calculate_dynamic_score


def generate_random_game_matrix(size: int = 2, payoff_range=(0, 10)):
    """Generate a random 2x2 or 3x3 game matrix in normal form.

    Returns a dict with structure:
    {
      "matrix": [
        [{"p1": val, "p2": val}, ...],
        ...
      ],
      "rows": list of row strategy names,
      "cols": list of column strategy names
    }
    """
    if size not in [2, 3]:
        size = 2

    # Strategy names
    row_names = ["A", "B", "C"][:size]
    col_names = ["X", "Y", "Z"][:size]

    # Generate random payoffs for each cell
    matrix = []
    for i in range(size):
        row = []
        for j in range(size):
            p1 = random.randint(*payoff_range)
            p2 = random.randint(*payoff_range)
            row.append({"p1": p1, "p2": p2})
        matrix.append(row)

    return {
        "matrix": matrix,
        "rows": row_names,
        "cols": col_names,
        "size": size
    }


def find_nash_equilibrium_pure(game_data):
    """Find all pure strategy Nash equilibria in a normal form game.

    Args:
        game_data: dict with "matrix", "rows", "cols"

    Returns:
        list of {"row": idx, "col": idx, "row_name": str, "col_name": str, "p1": val, "p2": val}
    """
    matrix = game_data["matrix"]
    rows = game_data["rows"]
    cols = game_data["cols"]
    size = len(rows)

    equilibria = []

    # For each cell (i, j), check if it's a Nash equilibrium
    for i in range(size):
        for j in range(size):
            p1_payoff = matrix[i][j]["p1"]
            p2_payoff = matrix[i][j]["p2"]

            # Check if player 1 cannot do better by unilaterally deviating (keeping column j)
            p1_best = True
            for i_prime in range(size):
                if matrix[i_prime][j]["p1"] > p1_payoff:
                    p1_best = False
                    break

            # Check if player 2 cannot do better by unilaterally deviating (keeping row i)
            p2_best = True
            for j_prime in range(size):
                if matrix[i][j_prime]["p2"] > p2_payoff:
                    p2_best = False
                    break

            # If both cannot improve unilaterally, it's a Nash equilibrium
            if p1_best and p2_best:
                equilibria.append({
                    "row": i,
                    "col": j,
                    "row_name": rows[i],
                    "col_name": cols[j],
                    "p1": p1_payoff,
                    "p2": p2_payoff
                })

    return equilibria


def format_game_matrix_for_display(game_data):
    """Format game matrix as a readable text representation.

    Format:
      Player 1 (rows) vs Player 2 (columns)

            X           Y
      A   (2, 3)     (1, 2)
      B   (4, 1)     (3, 0)
    """
    matrix = game_data["matrix"]
    rows = game_data["rows"]
    cols = game_data["cols"]

    lines = ["Jucător 1 (rânduri) vs Jucător 2 (coloane)\n"]

    # Header row
    header = "      " + "  ".join(f"{col:^8}" for col in cols)
    lines.append(header)

    # Data rows
    for i, row_name in enumerate(rows):
        cells = []
        for j in range(len(cols)):
            p1 = matrix[i][j]["p1"]
            p2 = matrix[i][j]["p2"]
            cells.append(f"({p1},{p2})")
        row_str = row_name + "   " + "  ".join(f"{cell:^8}" for cell in cells)
        lines.append(row_str)

    return "\n".join(lines)


def generate_nash_equilibrium_question(language_code: str = "en"):
    """Generate a question about Nash equilibrium in normal form games.

    Returns:
    {
      "question": str,
      "matrix_text": str (formatted game),
      "problem_key": str,
      "choices": [{"key": str, "name": str}, ...],
      "expected_equilibrium": list of equilibria,
      "has_equilibrium": bool
    }
    """
    # Generate random 2x2 or 3x3 game
    size = random.choice([2, 2, 2, 3])  # More likely 2x2
    game_data = generate_random_game_matrix(size=size, payoff_range=(0, 10))

    # Find Nash equilibria
    equilibria = find_nash_equilibrium_pure(game_data)
    has_eq = len(equilibria) > 0

    # Format matrix for display
    matrix_text = format_game_matrix_for_display(game_data)

    # Generate question text
    if language_code == "ro":
        question = (
            "Pentru jocul dat în forma normală de mai jos, există echilibru Nash pur? "
            "Dacă da, care este (sunt) acesta/acestea?"
        )
        choice_yes = "Da, există echilibru Nash pur"
        choice_no = "Nu, nu există echilibru Nash pur"
    else:
        question = (
            "For the given game in normal form below, is there a pure strategy Nash equilibrium? "
            "If yes, what is it (are they)?"
        )
        choice_yes = "Yes, there is a pure strategy Nash equilibrium"
        choice_no = "No, there is no pure strategy Nash equilibrium"

    # Create choices - the keys should ALWAYS match the meaning of the text
    choices = [
        {"key": "has_eq", "name": choice_yes},
        {"key": "no_eq", "name": choice_no}
    ]
    random.shuffle(choices)

    return {
        "question": question,
        "matrix_text": matrix_text,
        "game_data": game_data,
        "problem_key": f"nash_eq_{random.randint(1000, 9999)}",
        "category": "game_theory",
        "choices": choices,
        "expected_equilibrium": equilibria,
        "has_equilibrium": has_eq,
        "matrix_json": game_data["matrix"],  # For evaluation
        "rows": game_data["rows"],
        "cols": game_data["cols"]
    }


def evaluate_nash_answer(game_matrix, rows, cols, user_answer_key: str, user_explanation: str = "", problem_key: str = "nash_eq_default", lang: str = "en"):
    """Evaluate a user's answer about Nash equilibrium.

    Args:
        game_matrix: list of lists with {"p1": val, "p2": val}
        rows: list of row strategy names
        cols: list of column strategy names
        user_answer_key: "has_eq" or "no_eq"
        user_explanation: user's justification
        problem_key: identifier for the problem (for keyword lookup)
        lang: language code ("en" or "ro")

    Returns:
        dict with evaluation result including score
    """
    game_data = {
        "matrix": game_matrix,
        "rows": rows,
        "cols": cols
    }

    equilibria = find_nash_equilibrium_pure(game_data)
    has_eq = len(equilibria) > 0

    # Check if user's answer is correct
    is_correct = (user_answer_key == "has_eq" and has_eq) or (
        user_answer_key == "no_eq" and not has_eq)

    # Format equilibria for display and explanations based on language
    if lang == "ro":
        if has_eq:
            eq_str = "; ".join(
                [f"{e['row_name']},{e['col_name']}" for e in equilibria])
            correct_answer = f"Da, echilibrul(urile) Nash pur: {eq_str}"
            golden_explanation = (
                f"Echilibrul(urile) Nash pur în acest joc este/sunt: {eq_str}. "
                f"La fiecare echilibru, nici un jucător nu poate improve-ui payoff-ul "
                f"prin deviere unilaterală în timp ce celalalt jucător rămâne în aceeași strategie."
            )
        else:
            correct_answer = "Nu, nu există echilibru Nash pur"
            golden_explanation = (
                "Nu există echilibru Nash pur în acest joc. Pentru fiecare pereche de strategii, "
                "cel puțin un jucător poate improve-ui payoff-ul prin deviere unilaterală."
            )
    else:  # English
        if has_eq:
            eq_str = "; ".join(
                [f"{e['row_name']},{e['col_name']}" for e in equilibria])
            correct_answer = f"Yes, the pure strategy Nash equilibrium is/are: {eq_str}"
            golden_explanation = (
                f"The pure strategy Nash equilibrium/equilibria in this game is/are: {eq_str}. "
                f"At each equilibrium, no player can improve their payoff by unilaterally deviating "
                f"while the other player remains in the same strategy."
            )
        else:
            correct_answer = "No, there is no pure strategy Nash equilibrium"
            golden_explanation = (
                "There is no pure strategy Nash equilibrium in this game. For each pair of strategies, "
                "at least one player can improve their payoff by unilaterally deviating."
            )

    # Calculate score using the scoring service
    score_percent = 0
    score_breakdown = {}

    if is_correct:
        # 60% for correct answer
        score_percent = 60
        score_breakdown['correctness_score'] = "60/60"

        # Add points for justification (up to 40 more)
        if user_explanation and user_explanation.strip():
            try:
                score_result = calculate_dynamic_score(
                    is_correct_choice=True,
                    user_explanation=user_explanation,
                    golden_explanation=golden_explanation,
                    problem_key=problem_key,
                    lang='ro'
                )
                # calculate_dynamic_score returns (score, breakdown)
                score_percent, detailed_breakdown = score_result
                score_breakdown.update(detailed_breakdown)
            except Exception as e:
                # If scoring fails, just keep 60%
                score_breakdown['scoring_error'] = str(e)
        else:
            score_breakdown['justification'] = "No explanation provided (40 points missed)"
    else:
        # 0% for incorrect answer
        score_percent = 0
        score_breakdown['correctness_score'] = "0/60"
        score_breakdown['note'] = "Incorrect answer - no points awarded"

    return {
        "is_correct": is_correct,
        "user_answer": user_answer_key,
        "correct_answer": correct_answer,
        "golden_explanation": golden_explanation,
        "equilibria": equilibria,
        "has_equilibrium": has_eq,
        "explanation": user_explanation,
        "score_percent": score_percent,
        "score_breakdown": score_breakdown
    }
