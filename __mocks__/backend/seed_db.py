from app import create_app
from app.models import (db, ProblemType, Strategy, ProblemInfo, InstanceExample,
                        QuestionTemplate, ProblemTypeTranslation, StrategyTranslation,
                        ProblemInfoTranslation, InstanceExampleTranslation,
                        QuestionTemplateTranslation, ProblemKeyword)


def seed_database():
    """Clears and seeds the database with multilingual data including keywords."""
    print("Seeding multilingual database with keywords...")

    # Clear existing data
    db.drop_all()
    db.create_all()

    # --- Define Strategies, Problems, Infos, Instances, Templates ---
    # (This entire section remains unchanged from the previous version)
    # ...
    # --- Define Strategies ---
    strategies = {
        "backtracking": Strategy(key="backtracking"),
        "recursive": Strategy(key="recursive"),
        "csp": Strategy(key="csp"),
        "warnsdorff": Strategy(key="warnsdorff"),
        "minimax": Strategy(key="minimax"),
        "alpha_beta": Strategy(key="alpha_beta"),
        "a_star": Strategy(key="a_star", is_distractor=True),
        "q_learning": Strategy(key="q_learning", is_distractor=True),
        "value_iteration": Strategy(key="value_iteration", is_distractor=True),
        "greedy_bfs": Strategy(key="greedy_bfs", is_distractor=True),
        "genetic": Strategy(key="genetic", is_distractor=True),
    }
    for s in strategies.values():
        db.session.add(s)

    strategy_translations = [
        StrategyTranslation(
            strategy=strategies["backtracking"], language_code="en", name="Backtracking"),
        StrategyTranslation(
            strategy=strategies["backtracking"], language_code="ro", name="Backtracking"),
        StrategyTranslation(
            strategy=strategies["recursive"], language_code="en", name="Recursive Algorithm"),
        StrategyTranslation(
            strategy=strategies["recursive"], language_code="ro", name="Algoritm Recursiv"),
        StrategyTranslation(
            strategy=strategies["csp"], language_code="en", name="Constraint Satisfaction (CSP)"),
        StrategyTranslation(strategy=strategies["csp"], language_code="ro",
                            name="Rezolvarea Problemelor de Satisfacere a Constrângerilor (CSP)"),
        StrategyTranslation(
            strategy=strategies["warnsdorff"], language_code="en", name="Backtracking with Warnsdorff's Rule"),
        StrategyTranslation(
            strategy=strategies["warnsdorff"], language_code="ro", name="Backtracking cu Regula lui Warnsdorff"),
        StrategyTranslation(
            strategy=strategies["a_star"], language_code="en", name="A* Search"),
        StrategyTranslation(
            strategy=strategies["a_star"], language_code="ro", name="Căutare A*"),
        StrategyTranslation(
            strategy=strategies["q_learning"], language_code="en", name="Q-Learning"),
        StrategyTranslation(
            strategy=strategies["q_learning"], language_code="ro", name="Q-Learning"),
        StrategyTranslation(
            strategy=strategies["value_iteration"], language_code="en", name="Value Iteration"),
        StrategyTranslation(
            strategy=strategies["value_iteration"], language_code="ro", name="Iterarea Valorii"),
        StrategyTranslation(
            strategy=strategies["greedy_bfs"], language_code="en", name="Greedy Best-First Search"),
        StrategyTranslation(
            strategy=strategies["greedy_bfs"], language_code="ro", name="Căutare Greedy Best-First"),
        StrategyTranslation(
            strategy=strategies["genetic"], language_code="en", name="Genetic Algorithm"),
        StrategyTranslation(
            strategy=strategies["genetic"], language_code="ro", name="Algoritm Genetic"),
        StrategyTranslation(
            strategy=strategies["minimax"], language_code="en", name="Minimax"),
        StrategyTranslation(
            strategy=strategies["minimax"], language_code="ro", name="Minimax"),
        StrategyTranslation(
            strategy=strategies["alpha_beta"], language_code="en", name="Alpha-Beta Pruning"),
        StrategyTranslation(
            strategy=strategies["alpha_beta"], language_code="ro", name="Tăiere Alpha-Beta"),
    ]
    db.session.add_all(strategy_translations)

    # --- Define Problem Types ---
    problems = {
        "n_queens": ProblemType(key="n_queens"),
        "hanoi": ProblemType(key="hanoi"),
        "coloring": ProblemType(key="coloring"),
        "knight": ProblemType(key="knight"),
        "subset_sum_truck": ProblemType(key="subset_sum_truck"),
        "minimax_game": ProblemType(key="minimax_game"),
        "alpha_beta_pruning": ProblemType(key="alpha_beta_pruning"),
    }
    for p in problems.values():
        db.session.add(p)

    problem_translations = [
        ProblemTypeTranslation(
            problem_type=problems["n_queens"], language_code="en", name="N-Queens"),
        ProblemTypeTranslation(
            problem_type=problems["n_queens"], language_code="ro", name="N Regine"),
        ProblemTypeTranslation(
            problem_type=problems["hanoi"], language_code="en", name="Generalized Hanoi"),
        ProblemTypeTranslation(
            problem_type=problems["hanoi"], language_code="ro", name="Hanoi Generalizat"),
        ProblemTypeTranslation(
            problem_type=problems["coloring"], language_code="en", name="Graph Coloring"),
        ProblemTypeTranslation(
            problem_type=problems["coloring"], language_code="ro", name="Colorarea Grafurilor"),
        ProblemTypeTranslation(
            problem_type=problems["knight"], language_code="en", name="Knight's Tour"),
        ProblemTypeTranslation(
            problem_type=problems["knight"], language_code="ro", name="Turul Calului"),
        ProblemTypeTranslation(
            problem_type=problems["subset_sum_truck"], language_code="en", name="Truck Loading (Subset Sum)"),
        ProblemTypeTranslation(problem_type=problems["subset_sum_truck"],
                               language_code="ro", name="Încărcarea Camionului (Suma Submulțimilor)"),
        ProblemTypeTranslation(
            problem_type=problems["minimax_game"], language_code="en", name="Minimax Game Decision"),
        ProblemTypeTranslation(
            problem_type=problems["minimax_game"], language_code="ro", name="Decizie de Joc Minimax"),
        ProblemTypeTranslation(
            problem_type=problems["alpha_beta_pruning"], language_code="en", name="Alpha-Beta Pruning"),
        ProblemTypeTranslation(
            problem_type=problems["alpha_beta_pruning"], language_code="ro", name="Tăiere Alpha-Beta"),
    ]
    db.session.add_all(problem_translations)

    # --- Link Problems to Infos and Strategies ---
    infos = {
        "n_queens": ProblemInfo(problem_type=problems["n_queens"], correct_strategy=strategies["backtracking"]),
        "hanoi": ProblemInfo(problem_type=problems["hanoi"], correct_strategy=strategies["recursive"]),
        "coloring": ProblemInfo(problem_type=problems["coloring"], correct_strategy=strategies["csp"]),
        "knight": ProblemInfo(problem_type=problems["knight"], correct_strategy=strategies["warnsdorff"]),
        "subset_sum_truck": ProblemInfo(problem_type=problems["subset_sum_truck"], correct_strategy=strategies["backtracking"]),
        "minimax_game": ProblemInfo(problem_type=problems["minimax_game"], correct_strategy=strategies["minimax"]),
        "alpha_beta_pruning": ProblemInfo(problem_type=problems["alpha_beta_pruning"], correct_strategy=strategies["alpha_beta"]),
    }
    for i in infos.values():
        db.session.add(i)

    info_translations = [
        # N-Queens
        ProblemInfoTranslation(info=infos["n_queens"], language_code="en",
                               explanation="The n-queens problem is a classic constraint satisfaction problem. Backtracking is a perfect fit as it systematically explores the search space, placing queens one by one and backtracking when a placement violates the constraints."),
        ProblemInfoTranslation(info=infos["n_queens"], language_code="ro",
                               explanation="Problema celor N regine este o problemă clasică de satisfacere a constrângerilor. Backtracking se potrivește perfect, deoarece explorează sistematic spațiul de căutare, plasând regine una câte una și revenind atunci când o plasare încalcă constrângerile."),
        # Hanoi
        ProblemInfoTranslation(info=infos["hanoi"], language_code="en",
                               explanation="The Tower of Hanoi puzzle has a natural recursive structure. The solution for moving N disks can be broken down into solving the problem for N-1 disks, making a recursive algorithm the most direct approach."),
        ProblemInfoTranslation(info=infos["hanoi"], language_code="ro",
                               explanation="Puzzle-ul Turnurile din Hanoi are o structură recursivă naturală. Soluția pentru mutarea a N discuri poate fi descompusă în rezolvarea problemei pentru N-1 discuri, făcând un algoritm recursiv cea mai directă abordare."),
        # Coloring
        ProblemInfoTranslation(info=infos["coloring"], language_code="en",
                               explanation="Graph coloring fits the Constraint Satisfaction Problem framework perfectly. The variables are the nodes, the domains are the available colors, and the constraints are that no two adjacent nodes can have the same color."),
        ProblemInfoTranslation(info=infos["coloring"], language_code="ro",
                               explanation="Colorarea grafurilor se încadrează perfect în modelul problemelor de satisfacere a constrângerilor (CSP). Variabilele sunt nodurile, domeniile sunt culorile disponibile, iar constrângerile sunt ca oricare două noduri adiacente să nu aibă aceeași culoare."),
        # Knight's Tour
        ProblemInfoTranslation(info=infos["knight"], language_code="en",
                               explanation="The Knight's Tour is about finding a sequence of moves. Backtracking can explore possible tours. To make it efficient, a heuristic like Warnsdorff's Rule (always move to the square with the fewest onward moves) is crucial."),
        ProblemInfoTranslation(info=infos["knight"], language_code="ro",
                               explanation="Turul calului constă în găsirea unei secvențe de mutări. Backtracking poate explora tururi posibile. Pentru a-l eficientiza, o euristică precum Regula lui Warnsdorff (mută mereu pe câmpul cu cele mai puține continuări posibile) este crucială."),
        # Truck Loading
        ProblemInfoTranslation(info=infos["subset_sum_truck"], language_code="en",
                               explanation="This problem is equivalent to the Subset Sum Problem, where the goal is to find a subset of items that perfectly sum up to a target capacity. Backtracking is a standard method to explore all possible combinations of items to find a valid subset."),
        ProblemInfoTranslation(info=infos["subset_sum_truck"], language_code="ro",
                               explanation="Această problemă este echivalentă cu Problema Sumei Submulțimilor, unde scopul este de a găsi o submulțime de articole care însumează exact o capacitate țintă. Backtracking este o metodă standard pentru a explora toate combinațiile posibile de articole pentru a găsi o submulțime validă."),
        # Minimax
        ProblemInfoTranslation(info=infos["minimax_game"], language_code="en",
                               explanation="In perfect-information, zero-sum games, the Minimax strategy evaluates game states assuming both players choose optimal moves. It returns the action that maximizes the player's outcome while the opponent minimizes it."),
        ProblemInfoTranslation(info=infos["minimax_game"], language_code="ro",
                               explanation="În jocurile cu informație perfectă și sumă zero, strategia Minimax evaluează stările presupunând că ambii jucători aleg mișcări optime. Ea returnează acțiunea care maximizează rezultatul jucătorului în timp ce adversarul îl minimizează."),
        # Alpha-Beta
        ProblemInfoTranslation(info=infos["alpha_beta_pruning"], language_code="en",
                               explanation="Alpha-Beta pruning accelerates Minimax by skipping branches that cannot affect the final decision, maintaining two bounds (alpha for MAX, beta for MIN) while traversing the game tree."),
        ProblemInfoTranslation(info=infos["alpha_beta_pruning"], language_code="ro",
                               explanation="Tăierea Alpha-Beta accelerează Minimax sărind peste ramurile care nu pot influența decizia finală, menținând două limite (alpha pentru MAX, beta pentru MIN) în timpul parcurgerii arborelui de joc."),
    ]
    db.session.add_all(info_translations)

    # --- Add Instances ---
    instances = {
        "nq1": InstanceExample(problem_type=problems["n_queens"], key="nq1"), "nq2": InstanceExample(problem_type=problems["n_queens"], key="nq2"),
        "hanoi1": InstanceExample(problem_type=problems["hanoi"], key="hanoi1"), "hanoi2": InstanceExample(problem_type=problems["hanoi"], key="hanoi2"),
        "color1": InstanceExample(problem_type=problems["coloring"], key="color1"), "color2": InstanceExample(problem_type=problems["coloring"], key="color2"),
        "knight1": InstanceExample(problem_type=problems["knight"], key="knight1"), "knight2": InstanceExample(problem_type=problems["knight"], key="knight2"),
        "truck1": InstanceExample(problem_type=problems["subset_sum_truck"], key="truck1"), "truck2": InstanceExample(problem_type=problems["subset_sum_truck"], key="truck2"),
        "minimax1": InstanceExample(problem_type=problems["minimax_game"], key="minimax1"),
        "minimax2": InstanceExample(problem_type=problems["minimax_game"], key="minimax2"),
        "alpha1": InstanceExample(problem_type=problems["alpha_beta_pruning"], key="alpha1"),
        "alpha2": InstanceExample(problem_type=problems["alpha_beta_pruning"], key="alpha2"),
    }
    for i in instances.values():
        db.session.add(i)

    instance_translations = [
        InstanceExampleTranslation(
            instance=instances["nq1"], language_code="en", text="an 8x8 board"),
        InstanceExampleTranslation(
            instance=instances["nq1"], language_code="ro", text="o tablă de 8x8"),
        InstanceExampleTranslation(
            instance=instances["nq2"], language_code="en", text="a 4x4 board"),
        InstanceExampleTranslation(
            instance=instances["nq2"], language_code="ro", text="o tablă de 4x4"),
        InstanceExampleTranslation(
            instance=instances["hanoi1"], language_code="en", text="a puzzle with 4 pegs and 10 disks"),
        InstanceExampleTranslation(
            instance=instances["hanoi1"], language_code="ro", text="un puzzle cu 4 tije și 10 discuri"),
        InstanceExampleTranslation(
            instance=instances["hanoi2"], language_code="en", text="3 pegs and 8 disks"),
        InstanceExampleTranslation(
            instance=instances["hanoi2"], language_code="ro", text="3 tije și 8 discuri"),
        InstanceExampleTranslation(
            instance=instances["color1"], language_code="en", text="a map of 7 countries and 4 available colors"),
        InstanceExampleTranslation(
            instance=instances["color1"], language_code="ro", text="o hartă cu 7 țări și 4 culori disponibile"),
        InstanceExampleTranslation(
            instance=instances["color2"], language_code="en", text="a graph with 20 vertices and a palette of 5 colors"),
        InstanceExampleTranslation(
            instance=instances["color2"], language_code="ro", text="un graf cu 20 de noduri și o paletă de 5 culori"),
        InstanceExampleTranslation(
            instance=instances["knight1"], language_code="en", text="a standard 8x8 chessboard"),
        InstanceExampleTranslation(
            instance=instances["knight1"], language_code="ro", text="o tablă de șah standard de 8x8"),
        InstanceExampleTranslation(
            instance=instances["knight2"], language_code="en", text="a 5x5 board"),
        InstanceExampleTranslation(
            instance=instances["knight2"], language_code="ro", text="o tablă de 5x5"),
        InstanceExampleTranslation(
            instance=instances["truck1"], language_code="en", text="a truck with capacity 10 and items of size (3,2,6,4,5)"),
        InstanceExampleTranslation(instance=instances["truck1"], language_code="ro",
                                   text="un camion cu capacitatea 10 și cutii de dimensiuni (3,2,6,4,5)"),
        InstanceExampleTranslation(instance=instances["truck2"], language_code="en",
                                   text="filling a container of capacity 25 with items (11, 8, 7, 5)"),
        InstanceExampleTranslation(instance=instances["truck2"], language_code="ro",
                                   text="umplerea unui container de capacitate 25 cu articole (11, 8, 7, 5)"),
        InstanceExampleTranslation(
            instance=instances["minimax1"], language_code="en", text="a tic-tac-toe position where both players play optimally"),
        InstanceExampleTranslation(
            instance=instances["minimax1"], language_code="ro", text="o poziție de X și 0 în care ambii jucători joacă optim"),
        InstanceExampleTranslation(
            instance=instances["minimax2"], language_code="en", text="a deterministic zero-sum board game at mid-game"),
        InstanceExampleTranslation(instance=instances["minimax2"], language_code="ro",
                                   text="un joc de tablă determinist cu sumă zero, în mijlocul partidei"),
        InstanceExampleTranslation(
            instance=instances["alpha1"], language_code="en", text="a chess search at depth 4 with move ordering"),
        InstanceExampleTranslation(
            instance=instances["alpha1"], language_code="ro", text="o căutare în șah la adâncimea 4 cu ordonarea mutărilor"),
        InstanceExampleTranslation(
            instance=instances["alpha2"], language_code="en", text="a minimax tree where pruning skips losing branches"),
        InstanceExampleTranslation(instance=instances["alpha2"], language_code="ro",
                                   text="un arbore minimax unde tăierea sare peste ramurile pierzătoare"),
    ]
    db.session.add_all(instance_translations)

    # --- Add Question Templates ---
    templates = {
        "t1": QuestionTemplate(key="t1"), "t2": QuestionTemplate(key="t2"), "t3": QuestionTemplate(key="t3"),
        "gt1": QuestionTemplate(key="gt1", category="game_theory"),
        "gt2": QuestionTemplate(key="gt2", category="game_theory"),
    }
    for t in templates.values():
        db.session.add(t)

    template_translations = [
        QuestionTemplateTranslation(template=templates["t1"], language_code="en",
                                    template_text="For the '{problem_name}' problem, involving {instance_example}, which of the following is the most suitable solving strategy?"),
        QuestionTemplateTranslation(template=templates["t1"], language_code="ro",
                                    template_text="Pentru problema '{problem_name}', având în vedere {instance_example}, care este cea mai potrivită strategie de rezolvare?"),
        QuestionTemplateTranslation(template=templates["t2"], language_code="en",
                                    template_text="Given an instance of '{problem_name}' ({instance_example}), what is the best approach to find a solution?"),
        QuestionTemplateTranslation(template=templates["t2"], language_code="ro",
                                    template_text="Fiind dată o instanță a problemei '{problem_name}' ({instance_example}), care este cea mai bună abordare pentru a găsi o soluție?"),
        QuestionTemplateTranslation(template=templates["t3"], language_code="en",
                                    template_text="Which algorithm is most effective for solving '{problem_name}', such as the case with {instance_example}?"),
        QuestionTemplateTranslation(template=templates["t3"], language_code="ro",
                                    template_text="Ce algoritm este cel mai eficient pentru a rezolva '{problem_name}', cum ar fi în cazul cu {instance_example}?"),
        QuestionTemplateTranslation(template=templates["gt1"], language_code="en",
                                    template_text="In the context of {instance_example}, which game-tree search strategy should be applied?"),
        QuestionTemplateTranslation(template=templates["gt1"], language_code="ro",
                                    template_text="În contextul {instance_example}, ce strategie de parcurgere a arborelui de joc trebuie aplicată?"),
        QuestionTemplateTranslation(template=templates["gt2"], language_code="en",
                                    template_text="For {problem_name} when evaluating {instance_example}, which algorithm best balances optimality and efficiency?"),
        QuestionTemplateTranslation(template=templates["gt2"], language_code="ro",
                                    template_text="Pentru {problem_name}, atunci când evaluezi {instance_example}, ce algoritm echilibrează cel mai bine optimalitatea și eficiența?"),
    ]
    db.session.add_all(template_translations)

    # --- NEW: Add Keywords ---
    keywords_to_add = []

    # N-Queens
    en_nq_keys = ["constraint", "backtrack", "systematic",
                  "queen", "attack", "column", "row", "diagonal"]
    ro_nq_keys = ["constrângere", "backtracking", "sistematic",
                  "regină", "atac", "coloană", "linie", "diagonală"]
    for k in en_nq_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["n_queens"], language_code="en", keyword=k))
    for k in ro_nq_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["n_queens"], language_code="ro", keyword=k))

    # Hanoi
    en_hanoi_keys = ["recursive", "recursion", "disk", "peg", "tower", "n-1"]
    ro_hanoi_keys = ["recursiv", "recursivitate",
                     "disc", "tijă", "turn", "n-1"]
    for k in en_hanoi_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["hanoi"], language_code="en", keyword=k))
    for k in ro_hanoi_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["hanoi"], language_code="ro", keyword=k))

    # Coloring
    en_color_keys = ["constraint", "adjacent",
                     "node", "color", "map", "variable", "domain"]
    ro_color_keys = ["constrângere", "adiacent", "nod",
                     "culoare", "hartă", "variabilă", "domeniu"]
    for k in en_color_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["coloring"], language_code="en", keyword=k))
    for k in ro_color_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["coloring"], language_code="ro", keyword=k))

    # Knight's Tour
    en_knight_keys = ["heuristic", "warnsdorff",
                      "tour", "board", "moves", "backtrack"]
    ro_knight_keys = ["euristică", "warnsdorff",
                      "tur", "tablă", "mutări", "backtracking"]
    for k in en_knight_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["knight"], language_code="en", keyword=k))
    for k in ro_knight_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["knight"], language_code="ro", keyword=k))

    # Truck Loading
    en_truck_keys = ["subset", "sum", "capacity",
                     "item", "backtrack", "combination"]
    ro_truck_keys = ["submulțime", "sumă", "capacitate",
                     "articol", "backtracking", "combinație"]
    for k in en_truck_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["subset_sum_truck"], language_code="en", keyword=k))
    for k in ro_truck_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["subset_sum_truck"], language_code="ro", keyword=k))

    # Minimax Game
    en_minimax_keys = ["minimax", "max", "min",
                       "utility", "zero-sum", "optimal", "game tree"]
    ro_minimax_keys = ["minimax", "max", "min", "utilitate",
                       "sumă zero", "optimal", "arbore de joc"]
    for k in en_minimax_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["minimax_game"], language_code="en", keyword=k))
    for k in ro_minimax_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["minimax_game"], language_code="ro", keyword=k))

    # Alpha-Beta Pruning
    en_alpha_keys = ["alpha", "beta", "pruning",
                     "cutoff", "bound", "ordering", "branch"]
    ro_alpha_keys = ["alpha", "beta", "tăiere",
                     "oprire", "limită", "ordonare", "ramură"]
    for k in en_alpha_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["alpha_beta_pruning"], language_code="en", keyword=k))
    for k in ro_alpha_keys:
        keywords_to_add.append(ProblemKeyword(
            problem_type=problems["alpha_beta_pruning"], language_code="ro", keyword=k))

    db.session.add_all(keywords_to_add)

    # --- Final Commit ---
    db.session.commit()
    print("Database has been successfully seeded with multilingual content, keywords, and game theory problems!")


if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        seed_database()
