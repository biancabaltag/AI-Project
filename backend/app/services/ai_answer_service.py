"""
AI Answer Generator Service - ENHANCED VERSION
Specialized in Game Theory, Search Problems, and Constraint Satisfaction
Supports 20+ question types with intelligent detection and detailed responses
"""

import re


class AIAnswerGenerator:
    """Generates comprehensive answers using intelligent question categorization."""

    def __init__(self):
        # Always run in mock mode; no API keys are read or required
        self.mock_mode = True

    def detect_language(self, question: str) -> str:
        """Detect if question is in Romanian or English"""
        romanian_words = ['ce', 'este', 'cum', 'explica', 'explicați', 'funcționează',
                          'algoritm', 'problemă', 'cum se', 'de ce', 'când', 'unde']
        q_lower = question.lower()

        # Count Romanian word matches
        ro_count = sum(1 for word in romanian_words if word in q_lower)

        # If 2+ Romanian words found, it's Romanian
        return 'ro' if ro_count >= 2 else 'en'

    def detect_question_type(self, question: str) -> str:
        """
        Intelligently detect the type of question asked.

        Returns category: 'minimax', 'alpha_beta', 'nash', 'csp', 'n_queens',
                          'knight_tour', 'graph_coloring', 'dfs', 'bfs', 'astar',
                          'greedy', 'backtracking', 'forward_checking', 'ac3',
                          'mrv', 'dominant_strategy', 'zero_sum', 'prisoner_dilemma',
                          'tower_hanoi', 'hamiltonian', 'general'
        """
        q_lower = question.lower()

        # Game Theory - Minimax & Alpha-Beta
        if 'minimax' in q_lower or 'min-max' in q_lower:
            if 'alpha' in q_lower or 'beta' in q_lower or 'pruning' in q_lower:
                return 'alpha_beta'
            return 'minimax'

        # Check alpha-beta separately
        if 'alpha-beta' in q_lower or 'alpha beta' in q_lower or 'alphabeta' in q_lower:
            return 'alpha_beta'

        # Game Theory - Nash Equilibrium
        if 'nash' in q_lower or 'equilibrium' in q_lower:
            return 'nash'

        if 'dominant strategy' in q_lower or 'dominant' in q_lower:
            return 'dominant_strategy'

        if 'zero-sum' in q_lower or 'zero sum' in q_lower:
            return 'zero_sum'

        if 'prisoner' in q_lower and 'dilemma' in q_lower:
            return 'prisoner_dilemma'

        # CSP and Constraint Satisfaction
        if 'csp' in q_lower or 'constraint satisfaction' in q_lower:
            if 'forward checking' in q_lower or 'fc' in q_lower:
                return 'forward_checking'
            if 'arc consistency' in q_lower or 'ac-3' in q_lower or 'ac3' in q_lower or 'ac 3' in q_lower:
                return 'ac3'
            if 'mrv' in q_lower or 'minimum remaining' in q_lower:
                return 'mrv'
            return 'csp'

        # Check AC-3 even without CSP keyword
        if 'ac-3' in q_lower or 'ac3' in q_lower or ('ac' in q_lower and '3' in q_lower):
            return 'ac3'

        # Search Problems - Specific
        if 'n-queens' in q_lower or 'queens' in q_lower or 'n queens' in q_lower:
            return 'n_queens'

        if 'knight' in q_lower and ('tour' in q_lower or 'path' in q_lower):
            return 'knight_tour'

        if 'graph coloring' in q_lower or 'coloring' in q_lower or 'color graph' in q_lower:
            return 'graph_coloring'

        if 'tower of hanoi' in q_lower or 'hanoi' in q_lower or 'towers' in q_lower:
            return 'tower_hanoi'

        if 'hamiltonian' in q_lower:
            return 'hamiltonian'

        # Search Algorithms
        if 'depth-first' in q_lower or 'dfs' in q_lower or 'depth first' in q_lower:
            return 'dfs'

        if 'breadth-first' in q_lower or 'bfs' in q_lower or 'breadth first' in q_lower:
            return 'bfs'

        if 'a*' in q_lower or 'a star' in q_lower or 'astar' in q_lower:
            return 'astar'

        if 'greedy' in q_lower and ('best' in q_lower or 'first' in q_lower or 'search' in q_lower):
            return 'greedy'

        # General Backtracking
        if 'backtracking' in q_lower or 'backtrack' in q_lower:
            return 'backtracking'

        return 'general'

    def generate_answer(self, question: str, answer_type: str = 'detailed') -> str:
        """
        Generate AI answer to a validated question

        Args:
            question (str): User's question
            answer_type (str): 'brief' (1-2 sentences) or 'detailed' (with examples)

        Returns:
            str: AI-generated answer
        """
        question_type = self.detect_question_type(question)
        language = self.detect_language(question)
        return self._generate_answer_by_type(question_type, question, answer_type, language)

    def _generate_answer_by_type(self, qtype: str, question: str, answer_type: str, lang: str = 'en') -> str:
        """Generate answer based on detected question type and language"""

        # Map question types to answer generators
        answer_map = {
            'minimax': self._answer_minimax,
            'alpha_beta': self._answer_alpha_beta,
            'nash': self._answer_nash,
            'dominant_strategy': self._answer_dominant_strategy,
            'zero_sum': self._answer_zero_sum,
            'prisoner_dilemma': self._answer_prisoner_dilemma,
            'csp': self._answer_csp,
            'forward_checking': self._answer_forward_checking,
            'ac3': self._answer_ac3,
            'mrv': self._answer_mrv,
            'n_queens': self._answer_n_queens,
            'knight_tour': self._answer_knight_tour,
            'graph_coloring': self._answer_graph_coloring,
            'tower_hanoi': self._answer_tower_hanoi,
            'hamiltonian': self._answer_hamiltonian,
            'dfs': self._answer_dfs,
            'bfs': self._answer_bfs,
            'astar': self._answer_astar,
            'greedy': self._answer_greedy,
            'backtracking': self._answer_backtracking,
        }

        # Get appropriate answer generator
        generator = answer_map.get(qtype, self._answer_general)
        return generator(answer_type, lang)

    # ========== GAME THEORY ANSWERS ==========

    def _answer_minimax(self, answer_type: str, lang: str = 'en') -> str:
        if lang == 'ro':
            if answer_type == 'brief':
                return "Minimax este un algoritm de luare a deciziilor care evaluează nodurile unui arbore de joc presupunând că ambii jucători joacă optim, alegând mișcări care maximizează utilitatea unui jucător și minimizează pe a adversarului."
            return """Algoritmul Minimax:

1. CONCEPT: Minimax evaluează un arbore de joc prin atribuirea de valori nodurilor, alternând între niveluri MAX (maximizare) și MIN (minimizare).

2. ALGORITM:
   - Atribuie valori nodurilor frunză în funcție de rezultatul jocului
   - Calculează recursiv valorile părinților: MAX ia cel mai mare copil, MIN ia cel mai mic
   - Returnează valoarea rădăcinii ca scor al mutării optime

3. EXEMPLU (X și 0):
   - Dacă poziția este câștigătoare: valoare = +1
   - Dacă poziția este pierdută: valoare = -1
   - Dacă poziția este remiză: valoare = 0

4. COMPLEXITATE:
   - Timp: O(b^d) unde b=factor de ramificare, d=adâncime
   - Spațiu: O(d) pentru stiva de recursivitate

5. ÎMBUNĂTĂȚIRE: Tăierea Alpha-Beta poate reduce complexitatea la O(b^(d/2))

6. OBSERVAȚIE CHEIE: Presupune că adversarul joacă optim (cel mai rău caz pentru noi)"""

        # English version
        if answer_type == 'brief':
            return "Minimax is a decision-making algorithm that evaluates game tree nodes assuming both players play optimally, choosing moves that maximize one player's utility while minimizing the opponent's."
        return """Minimax Algorithm:

1. CONCEPT: Minimax evaluates a game tree by assigning values to nodes, alternating between MAX (maximizing) and MIN (minimizing) levels.

2. ALGORITHM:
   - Assign values to leaf nodes based on game outcome
   - Recursively compute parent values: MAX takes highest child, MIN takes lowest
   - Return root value as optimal move score

3. EXAMPLE (Tic-Tac-Toe):
   - If position is winning: value = +1
   - If position is losing: value = -1
   - If position is draw: value = 0

4. COMPLEXITY:
   - Time: O(b^d) where b=branching factor, d=depth
   - Space: O(d) for recursion stack

5. IMPROVEMENT: Alpha-Beta Pruning can reduce complexity to O(b^(d/2))

6. KEY INSIGHT: Assumes opponent plays optimally (worst case for us)"""

    def _answer_alpha_beta(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Alpha-Beta Pruning optimizes Minimax by eliminating branches that cannot affect the final decision, reducing the search complexity from O(b^d) to approximately O(b^(d/2))."
        return """Alpha-Beta Pruning:

1. CONCEPT: Maintains two bounds (alpha and beta) during Minimax search, pruning branches that cannot improve the current best score.

2. ALGORITHM:
   - Alpha: best value MAX can guarantee (lower bound for MAX)
   - Beta: best value MIN can guarantee (upper bound for MIN)
   - If alpha >= beta, prune remaining branches
   - Update bounds as we explore tree

3. PRUNING RULES:
   At MAX node: if value >= beta, prune (MIN won't allow this path)
   At MIN node: if value <= alpha, prune (MAX has better option elsewhere)

4. EXAMPLE:
   MAX node has alpha=3. Child returns 5 but beta=4.
   Since 5 >= 4, MIN parent won't choose this branch. PRUNE!

5. COMPLEXITY:
   - Best case: O(b^(d/2)) - with good move ordering
   - Worst case: O(b^d) - if unlucky ordering
   - Average: Much better than plain Minimax

6. OPTIMIZATION: Order moves by likely value (best first) for maximum pruning

7. PRACTICAL GAIN: Can search twice as deep in same time!"""

    def _answer_nash(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Nash Equilibrium is a game state where no player can improve their outcome by unilaterally changing strategy, assuming other players don't change."
        return """Nash Equilibrium:

1. CONCEPT: State where each player's strategy is optimal given others' strategies. No player wants to deviate unilaterally.

2. FORMAL DEFINITION:
   Strategy profile (s1, s2, ..., sn) is Nash Equilibrium if for each player i:
   ui(si, s-i) >= ui(si', s-i) for all alternative strategies si'

3. FINDING NASH EQUILIBRIUM:
   - Check each strategy combination
   - For each player, verify no better response exists
   - If true for all players, it's a Nash Equilibrium

4. EXAMPLE (Prisoner's Dilemma):
   Matrix:     Cooperate  Defect
   Cooperate    (-1,-1)   (-6, 0)
   Defect       (0, -6)   (-5,-5)
   
   Nash EQ: (Defect, Defect) = (-5,-5)
   Why? If I cooperate while other defects, I get -6 (worse than -5)

5. TYPES:
   - Pure Strategy NE: deterministic choices
   - Mixed Strategy NE: probabilistic choices

6. KEY PROPERTY: Every finite game has at least one Nash Equilibrium (pure or mixed)

7. CHECKING: For each cell, verify no row/column player wants to move"""

    def _answer_dominant_strategy(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "A dominant strategy is one that yields better payoff than any other strategy regardless of opponents' choices."
        return """Dominant Strategy:

1. DEFINITION: Strategy that is better than all alternatives, no matter what opponents do.

2. TYPES:
   - Strictly dominant: Always better
   - Weakly dominant: Never worse, sometimes better

3. CHECKING:
   For strategy S to be dominant:
   - Compare S to each alternative strategy
   - Check all opponent strategy combinations
   - If S is better in ALL cases, it's dominant

4. EXAMPLE:
   Matrix:       Left    Right
   Up            (3,2)   (5,1)
   Down          (1,3)   (2,4)
   
   For Row player: Up dominant (3>1 when Left, 5>2 when Right)

5. NASH CONNECTION: If both players have dominant strategies, playing them is a Nash Equilibrium

6. NOTE: Not all games have dominant strategies!"""

    def _answer_zero_sum(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Zero-sum games are competitive scenarios where one player's gain equals another's loss, with total payoff always summing to zero."
        return """Zero-Sum Games:

1. DEFINITION: Game where sum of all payoffs equals zero. One player's gain = opponent's loss.

2. PROPERTIES:
   - Purely competitive (no cooperation benefits)
   - Minimax optimal strategy exists
   - Can use game tree or payoff matrix

3. EXAMPLES:
   - Chess, Checkers, Poker (with fixed pot)
   - Rock-Paper-Scissors
   - Matching pennies

4. REPRESENTATION:
   Often show only one player's payoff (other is negative):
   Matrix:    Left  Right
   Up          3     -2
   Down       -1      4
   
   Row wins 3, Column loses 3 when (Up, Left)

5. MINIMAX THEOREM: Every zero-sum game has a value (minimax = maximin)

6. CONTRAST: Non-zero-sum games can have win-win or lose-lose outcomes"""

    def _answer_prisoner_dilemma(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Prisoner's Dilemma is a classic game theory example where rational self-interest leads both players to suboptimal outcomes (mutual defection instead of mutual cooperation)."
        return """Prisoner's Dilemma:

1. SCENARIO: Two prisoners interrogated separately. Each can betray or stay silent.

2. PAYOFF MATRIX:
   Matrix:         Cooperate  Defect
   Cooperate        (-1,-1)   (-6, 0)
   Defect           (0, -6)   (-5,-5)
   
   (Years in prison - lower is better)

3. ANALYSIS:
   - If partner cooperates: Better to defect (0 > -1)
   - If partner defects: Better to defect (-5 > -6)
   - Defection is DOMINANT strategy for both!

4. PARADOX:
   - Rational play: Both defect → (-5,-5)
   - Optimal outcome: Both cooperate → (-1,-1)
   - But cooperation is unstable!

5. NASH EQUILIBRIUM: (Defect, Defect)
   Why? No unilateral improvement possible

6. REAL APPLICATIONS:
   - Arms races, Price wars, Environmental treaties
   - Shows why cooperation is hard without enforcement"""

    # ========== CSP ANSWERS ==========

    def _answer_csp(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "A Constraint Satisfaction Problem (CSP) involves finding assignments to variables that satisfy all constraints, typically solved using backtracking with constraint propagation."
        return """Constraint Satisfaction Problem (CSP):

1. COMPONENTS:
   - Variables: X1, X2, ..., Xn
   - Domains: D1, D2, ..., Dn (possible values for each variable)
   - Constraints: Relations that must hold between variables

2. SOLVING METHODS:
   a) Backtracking: Assign values; if conflict, backtrack
   b) Forward Checking (FC): Remove inconsistent values from unassigned domains
   c) Arc Consistency (AC-3): Reduce domains before search
   d) Heuristics: MRV, Degree, LCV for variable/value ordering

3. EXAMPLE (Graph 3-Coloring):
   Variables: {A, B, C, D} (graph nodes)
   Domains: {Red, Green, Blue} for each
   Constraints: Adjacent nodes must differ
   
   Solution: A=Red, B=Green, C=Blue, D=Red (if A-B, B-C, C-D edges)

4. COMPLEXITY: NP-complete in general

5. OPTIMIZATION TECHNIQUES:
   - Constraint propagation reduces search space early
   - Smart heuristics choose promising branches first
   - Forward checking detects dead-ends sooner

6. APPLICATIONS:
   - Sudoku, Map coloring, Scheduling, Resource allocation"""

    def _answer_forward_checking(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Forward Checking (FC) maintains arc consistency by removing values from unassigned variables' domains that conflict with the current assignment, detecting failures early."
        return """Forward Checking (FC):

1. CONCEPT: After assigning variable X=v, remove inconsistent values from domains of unassigned neighbors.

2. ALGORITHM:
   - Assign X = v
   - For each unassigned neighbor Y of X:
     * Remove values from D(Y) that violate constraints with X=v
     * If D(Y) becomes empty → BACKTRACK immediately
   - Continue to next variable

3. ADVANTAGE: Detects conflicts BEFORE assigning the conflicting variable

4. EXAMPLE (Graph Coloring):
   Assign A=Red
   Forward check: Remove Red from domains of A's neighbors
   If neighbor B has domain {Red} → empty domain → backtrack now!

5. COMPLEXITY:
   - Extra overhead per assignment: O(d × neighbors)
   - But drastically reduces search tree size

6. WHEN TO USE: Always! It's cheap and very effective

7. COMPARISON:
   - Better than: Plain backtracking (detects failures late)
   - Weaker than: Arc Consistency AC-3 (doesn't propagate fully)"""

    def _answer_ac3(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Arc Consistency Algorithm 3 (AC-3) enforces consistency between pairs of variables by iteratively removing values that have no supporting values in constrained neighbors."
        return """Arc Consistency AC-3:

1. CONCEPT: Make every arc (X,Y) consistent - every value in D(X) has at least one compatible value in D(Y).

2. ALGORITHM:
   - Queue = all arcs (X,Y) where X,Y constrained
   - While queue not empty:
     * Remove arc (X,Y)
     * If Revise(X,Y) changed D(X):
       + Add all arcs (Z,X) to queue (Z ≠ Y)
   
   Revise(X,Y):
     For each x in D(X):
       If no y in D(Y) satisfies constraint(X=x, Y=y):
         Remove x from D(X)

3. EXAMPLE (Binary Constraints):
   X ≠ Y, X ∈ {1,2}, Y ∈ {1,3}
   Arc (X,Y): For X=1, Y can be 3 ✓. For X=2, Y can be 1 or 3 ✓
   Arc (Y,X): For Y=1, X can be 2 ✓. For Y=3, X can be 1 or 2 ✓
   Both arcs consistent!

4. COMPLEXITY:
   - Time: O(ed³) where e=arcs, d=domain size
   - Each arc checked at most d times

5. POWER: Can solve CSP without search if strong enough constraints!

6. USAGE: Run AC-3 BEFORE backtracking to reduce domains

7. LIMITATION: Only checks pairs, misses higher-order inconsistencies"""

    def _answer_mrv(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Minimum Remaining Values (MRV) heuristic chooses the variable with fewest legal values left, failing fast on dead ends."
        return """Minimum Remaining Values (MRV):

1. CONCEPT: Choose variable with SMALLEST domain to assign next.

2. RATIONALE:
   - Most constrained variable most likely to cause failure
   - Better to fail fast and backtrack early
   - Reduces wasted work on doomed branches

3. ALGORITHM:
   - After each assignment, update remaining domains
   - Next variable = argmin(|D(Xi)|) for unassigned Xi
   - Break ties with Degree heuristic (most constraints)

4. EXAMPLE (Sudoku):
   Cell A has {1,2,3} possible
   Cell B has {7,8,9,4,5} possible
   Cell C has {6} possible
   
   MRV chooses C first (only 1 value) → immediate progress or failure

5. EFFECTIVENESS:
   - Dramatically reduces search tree
   - Often finds solution or failure exponentially faster

6. COST: Trivial - just track domain sizes

7. ALTERNATIVE: Most Constraining Variable (Degree) for initial choice"""

    # ========== SEARCH PROBLEMS ANSWERS ==========

    def _answer_n_queens(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "The N-Queens problem requires placing N queens on an NxN chessboard such that no two queens attack each other (same row, column, or diagonal)."
        return """N-Queens Problem:

1. PROBLEM: Place N queens on NxN board where no two queens threaten each other.

2. CONSTRAINTS:
   - No two queens in same row
   - No two queens in same column
   - No two queens on same diagonal

3. BACKTRACKING ALGORITHM:
   - Place queens row by row (ensures row constraint)
   - For each row, try each column:
     * Check if position safe (column & diagonals)
     * If safe, place queen and recurse to next row
     * If recursion fails, remove queen and try next column
   - If all rows filled → solution found!

4. SAFETY CHECK:
   For position (row, col), check:
   - Column col not used by previous queens
   - Diagonal (row-col) not used
   - Anti-diagonal (row+col) not used

5. EXAMPLE (4-Queens):
   Solution: Queens at (0,1), (1,3), (2,0), (3,2)
   Visualization:
   . Q . .
   . . . Q
   Q . . .
   . . Q .

6. COMPLEXITY:
   - Time: O(N!) worst case
   - Space: O(N) for recursion + tracking

7. OPTIMIZATIONS:
   - Use bitmasks for O(1) conflict checking
   - Symmetry breaking reduces search by factor 8"""

    def _answer_knight_tour(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Knight's Tour problem asks to find a sequence of knight moves visiting every square on a chessboard exactly once."
        return """Knight's Tour Problem:

1. PROBLEM: Find path for knight to visit all squares on board exactly once.

2. KNIGHT MOVES: L-shaped (2 squares one direction, 1 perpendicular)
   Possible moves from (x,y):
   (x±2,y±1), (x±1,y±2) - up to 8 moves

3. BACKTRACKING ALGORITHM:
   - Start at any square
   - Try each valid knight move
   - Mark square as visited
   - Recursively continue from new square
   - If stuck, backtrack and try different move
   - Success when all squares visited

4. WARNSDORFF'S HEURISTIC:
   - Always move to square with fewest onward moves
   - Dramatically reduces backtracking
   - Often finds solution without any backtracking!

5. EXAMPLE (8×8 board):
   Full tour exists (many solutions)
   Can be open (end anywhere) or closed (return to start)

6. COMPLEXITY:
   - Brute force: O(8^(N²)) - intractable
   - With Warnsdorff: O(N²) - very fast!

7. VARIANTS:
   - Closed tour: path returns to start
   - Different board sizes: some impossible (e.g., 4×4)"""

    def _answer_graph_coloring(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Graph Coloring assigns colors to vertices such that no adjacent vertices share the same color, minimizing the number of colors used."
        return """Graph Coloring Problem:

1. PROBLEM: Assign colors to graph vertices so adjacent vertices have different colors.

2. APPLICATIONS:
   - Map coloring (countries sharing border must differ)
   - Register allocation (conflicting variables need different registers)
   - Scheduling (conflicting tasks need different time slots)

3. BACKTRACKING ALGORITHM:
   - Order vertices (e.g., by degree)
   - For each vertex:
     * Try each color
     * Check if adjacent vertices use this color
     * If safe, assign and recurse to next vertex
     * If fails, try next color
   - If all vertices colored → solution!

4. CHROMATIC NUMBER: Minimum colors needed
   - Trees: 2 colors (bipartite)
   - Cycles: 2 (even length) or 3 (odd length)
   - Complete graph Kn: n colors

5. EXAMPLE (4-nodes, 3 edges):
   Graph: A-B, B-C, C-D
   Solution: A=Red, B=Blue, C=Red, D=Blue (2 colors)

6. HEURISTICS:
   - Largest Degree First: Color high-degree vertices first
   - DSatur: Color vertex with most colored neighbors

7. COMPLEXITY:
   - Decision version: NP-complete
   - 3-coloring: NP-complete
   - 2-coloring: Polynomial (check if bipartite)"""

    def _answer_tower_hanoi(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Tower of Hanoi is a puzzle where you move N disks from one peg to another using a spare peg, never placing larger disk on smaller."
        return """Tower of Hanoi:

1. PROBLEM: Move N disks from source peg to destination peg using auxiliary peg.

2. RULES:
   - Only one disk moves at a time
   - Only top disk from any peg can be moved
   - Larger disk cannot go on smaller disk

3. RECURSIVE ALGORITHM:
   To move N disks from A to C using B:
   - Move N-1 disks from A to B using C
   - Move disk N from A to C
   - Move N-1 disks from B to C using A
   
   Base case: Move 1 disk directly

4. EXAMPLE (3 disks):
   Move 2 disks A→B: move 1 A→C, move 2 A→B, move 1 C→B
   Move disk 3 A→C: done
   Move 2 disks B→C: move 1 B→A, move 2 B→C, move 1 A→C

5. MOVES REQUIRED: 2^N - 1
   - 3 disks: 7 moves
   - 10 disks: 1023 moves
   - 64 disks: 18 quintillion moves!

6. COMPLEXITY:
   - Time: O(2^N) - exponential
   - Space: O(N) - recursion depth

7. KEY INSIGHT: Recursive structure makes elegant solution"""

    def _answer_hamiltonian(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Hamiltonian Path problem asks to find a path visiting every vertex exactly once; Hamiltonian Cycle returns to start."
        return """Hamiltonian Path/Cycle:

1. DEFINITIONS:
   - Hamiltonian Path: Visits every vertex exactly once
   - Hamiltonian Cycle: Path that returns to starting vertex

2. BACKTRACKING ALGORITHM:
   - Start at vertex v
   - Try each unvisited neighbor
   - Mark as visited and recurse
   - If all vertices visited → success!
   - If cycle required, check edge back to start

3. EXAMPLE:
   Graph: 1-2-3-4, 1-4
   Ham. Path: 1→2→3→4 ✓
   Ham. Cycle: 1→2→3→4→1 ✓

4. COMPLEXITY:
   - Decision problem: NP-complete
   - No polynomial algorithm known
   - Brute force: Try all N! permutations

5. CONTRAST WITH EULERIAN:
   - Hamiltonian: Visit each VERTEX once
   - Eulerian: Visit each EDGE once
   - Eulerian has polynomial test!

6. NECESSARY (not sufficient) CONDITIONS:
   - Graph must be connected
   - Degree ≥ 2 for all vertices (for cycle)

7. APPLICATIONS:
   - Traveling Salesman (with weights)
   - DNA sequencing
   - Circuit board testing"""

    # ========== SEARCH ALGORITHMS ANSWERS ==========

    def _answer_dfs(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Depth-First Search (DFS) explores as far as possible along each branch before backtracking, using a stack (or recursion)."
        return """Depth-First Search (DFS):

1. CONCEPT: Explore deeply down each branch before trying alternatives.

2. ALGORITHM:
   - Use stack (or recursion)
   - Push start node
   - While stack not empty:
     * Pop node
     * If goal → return success
     * Mark as visited
     * Push unvisited neighbors

3. PROPERTIES:
   - Complete: Yes (finite graphs)
   - Optimal: NO - finds any solution, not shortest
   - Time: O(b^m) where m = maximum depth
   - Space: O(bm) - much better than BFS!

4. EXAMPLE (Tree):
       A
      / \\
     B   C
    / \\
   D   E
   
   DFS order: A → B → D → E → C

5. ADVANTAGES:
   - Memory efficient (only stores current path)
   - Good for decision trees
   - Natural with recursion

6. DISADVANTAGES:
   - Can get stuck in infinite depth
   - Doesn't find shortest path
   - May miss close solutions

7. VARIANTS:
   - Iterative Deepening DFS: Combines DFS space with BFS completeness
   - Depth-Limited DFS: Prevents infinite depth"""

    def _answer_bfs(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Breadth-First Search (BFS) explores all neighbors at current depth before moving deeper, using a queue to guarantee shortest path."
        return """Breadth-First Search (BFS):

1. CONCEPT: Explore all neighbors at current level before going deeper.

2. ALGORITHM:
   - Use queue (FIFO)
   - Enqueue start node
   - While queue not empty:
     * Dequeue node
     * If goal → return success
     * Mark as visited
     * Enqueue all unvisited neighbors

3. PROPERTIES:
   - Complete: Yes
   - Optimal: YES (if costs equal)
   - Time: O(b^d) where d = depth of solution
   - Space: O(b^d) - stores entire frontier!

4. EXAMPLE (Tree):
       A
      / \\
     B   C
    / \\
   D   E
   
   BFS order: A → B → C → D → E

5. ADVANTAGES:
   - Finds shortest path
   - Systematic exploration
   - Good for shallow solutions

6. DISADVANTAGES:
   - Memory intensive (stores all frontier)
   - Slow for deep solutions
   - Doesn't use heuristics

7. APPLICATIONS:
   - Shortest path in unweighted graphs
   - Level-order tree traversal
   - Web crawling (with depth limit)"""

    def _answer_astar(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "A* Search combines actual cost g(n) with heuristic estimate h(n) to goal, expanding f(n)=g(n)+h(n) nodes in best-first order."
        return """A* Search Algorithm:

1. CONCEPT: Best-first search using f(n) = g(n) + h(n)
   - g(n): actual cost from start to n
   - h(n): estimated cost from n to goal
   - f(n): estimated total cost through n

2. ALGORITHM:
   - Priority queue ordered by f(n)
   - Start with initial node
   - While queue not empty:
     * Pop node with lowest f(n)
     * If goal → reconstruct path
     * For each neighbor:
       + Calculate g, h, and f
       + If better path, update and enqueue

3. PROPERTIES:
   - Complete: Yes (with admissible h)
   - Optimal: YES (with admissible & consistent h)
   - Time: Exponential (but better than uninformed)
   - Space: O(b^d) - stores frontier

4. HEURISTIC REQUIREMENTS:
   - Admissible: h(n) ≤ true cost (never overestimate)
   - Consistent: h(n) ≤ cost(n,n') + h(n') (triangle inequality)

5. EXAMPLE (Grid pathfinding):
   Manhattan distance: h(n) = |x-goal_x| + |y-goal_y|
   Euclidean distance: h(n) = √[(x-goal_x)² + (y-goal_y)²]

6. COMPARISON TO DIJKSTRA:
   - Dijkstra: A* with h(n)=0
   - A* expands fewer nodes with good heuristic

7. APPLICATIONS:
   - GPS navigation
   - Game pathfinding
   - Robot motion planning"""

    def _answer_greedy(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Greedy Best-First Search expands nodes with lowest heuristic h(n) only, ignoring actual cost - fast but not optimal."
        return """Greedy Best-First Search:

1. CONCEPT: Expand node that APPEARS closest to goal (lowest h(n)), ignoring cost so far.

2. ALGORITHM:
   - Priority queue ordered by h(n) only
   - Always expand node with best heuristic
   - Don't track g(n) (path cost)

3. PROPERTIES:
   - Complete: NO (can get stuck in loops)
   - Optimal: NO (ignores actual cost)
   - Time: O(b^m) worst case
   - Space: O(b^m)

4. COMPARISON:
   - A*: f(n) = g(n) + h(n) [optimal]
   - Greedy: f(n) = h(n) [fast but risky]
   - Greedy can be much faster but finds suboptimal paths

5. EXAMPLE (Grid):
   Start at (0,0), Goal at (5,5)
   Greedy always moves toward (5,5)
   May take long detour if obstacles in way!

6. ADVANTAGES:
   - Very fast when heuristic good
   - Low memory if solution exists

7. DISADVANTAGES:
   - Not optimal (can find very bad paths)
   - Not complete (can loop)
   - Unpredictable behavior

8. USE CASE: When speed matters more than optimality"""

    def _answer_backtracking(self, answer_type: str, lang: str = 'en') -> str:
        if answer_type == 'brief':
            return "Backtracking systematically tries partial solutions and abandons them ('backtracks') when determined they cannot lead to valid complete solutions."
        return """Backtracking:

1. CONCEPT: Build solution incrementally; abandon partial solutions that cannot lead to valid solutions.

2. GENERAL ALGORITHM:
   - Choose next decision point
   - Try each option:
     * Make choice
     * Check if still valid
     * If valid, recurse
     * If invalid or recursion fails, undo choice (backtrack)
   - If all options tried without success → fail

3. KEY COMPONENTS:
   - Choice: What to decide
   - Constraints: What makes choice invalid
   - Goal: When is solution complete

4. EXAMPLE TEMPLATE (Pseudocode):
   ```
   backtrack(solution):
     if solution complete: return success
     for each choice:
       if valid(choice):
         make(choice)
         if backtrack(solution): return success
         undo(choice)  # BACKTRACK
     return failure
   ```

5. APPLICATIONS:
   - N-Queens, Sudoku, Crosswords
   - Maze solving, Knights Tour
   - Subset sum, Permutations

6. OPTIMIZATION TECHNIQUES:
   - Constraint propagation (detect failures early)
   - Heuristics (choose promising options first)
   - Pruning (eliminate infeasible branches)

7. COMPLEXITY:
   - Worst case: Often exponential O(b^d)
   - With pruning: Can be much better in practice"""

    def _answer_general(self, answer_type: str, lang: str = 'en') -> str:
        """Fallback for questions not matching specific categories"""
        return """I can help with questions about:

GAME THEORY:
- Minimax and Alpha-Beta Pruning
- Nash Equilibrium and Dominant Strategies
- Zero-sum games and Prisoner's Dilemma

CONSTRAINT SATISFACTION:
- CSP solving with Backtracking
- Forward Checking and Arc Consistency (AC-3)
- MRV, Degree, and LCV heuristics

SEARCH PROBLEMS:
- N-Queens, Knight's Tour, Graph Coloring
- Tower of Hanoi, Hamiltonian Path
- DFS, BFS, A*, Greedy Best-First Search

Please ask a more specific question about any of these topics, or describe a problem you'd like to solve!

Example questions:
- "Explain minimax algorithm"
- "How does AC-3 work?"
- "What is Nash equilibrium?"
- "Solve N-Queens problem with backtracking"
"""
