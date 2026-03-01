"""
AI Calculator Service - Computes real answers using backend algorithms
Parses user questions with variable input and executes appropriate algorithms
"""

import re
from typing import Dict, Any, Optional, List, Tuple


class AICalculatorService:
    """Service that parses questions and computes actual answers using algorithms."""

    def __init__(self):
        self.supported_types = ['nash', 'minimax', 'csp', 'search']

    def detect_question_type(self, question: str) -> str:
        """Detect the type of computational question."""
        q_lower = question.lower()

        # Check for strategy selection questions first
        if ('strategi' in q_lower or 'strategy' in q_lower) and ('potrivit' in q_lower or 'suitable' in q_lower or 'best' in q_lower or 'optim' in q_lower):
            return 'strategy_selection'

        if 'nash' in q_lower or 'equilibrium' in q_lower or 'normal form' in q_lower:
            return 'nash'
        if 'minimax' in q_lower or 'alpha-beta' in q_lower or 'game tree' in q_lower:
            return 'minimax'
        if 'csp' in q_lower or 'constraint' in q_lower or 'backtracking' in q_lower:
            return 'csp'
        if 'search' in q_lower or 'bfs' in q_lower or 'dfs' in q_lower:
            return 'search'

        return 'unknown'

    def parse_nash_equilibrium_question(self, question: str) -> Optional[Dict[str, Any]]:
        """
        Parse a Nash equilibrium question and extract the game matrix.

        Example input:
        "For the given game in normal form below, is there a pure strategy Nash equilibrium?

        Jucător 1 (rânduri) vs Jucător 2 (coloane)

              X         Y
        A    (4,10)    (9,7)
        B    (7,7)     (7,3)"

        Returns:
        {
            "matrix": [[{"p1": 4, "p2": 10}, {"p1": 9, "p2": 7}],
                       [{"p1": 7, "p2": 7}, {"p1": 7, "p2": 3}]],
            "rows": ["A", "B"],
            "cols": ["X", "Y"],
            "size": 2
        }
        """
        try:
            lines = question.strip().split('\n')

            # Find column headers (X, Y, Z)
            col_line = None
            col_line_idx = -1
            for idx, line in enumerate(lines):
                # Look for line with single letters separated by spaces
                stripped = line.strip()
                if stripped and re.match(r'^[A-Z]\s+[A-Z]', stripped):
                    col_line = stripped
                    col_line_idx = idx
                    break

            if col_line is None:
                return None

            # Parse column names
            cols = re.findall(r'\b([A-Z])\b', col_line)
            if not cols:
                return None

            # Parse data rows (after column header)
            matrix = []
            rows = []

            for line in lines[col_line_idx + 1:]:
                stripped = line.strip()
                if not stripped:
                    continue

                # Match pattern: "A    (4,10)    (9,7)"
                # First, extract row name
                row_match = re.match(r'^([A-Z])\s+', stripped)
                if not row_match:
                    continue

                row_name = row_match.group(1)
                rows.append(row_name)

                # Extract all payoff pairs (p1, p2)
                payoff_pattern = r'\((\d+),\s*(\d+)\)'
                payoffs = re.findall(payoff_pattern, stripped)

                if len(payoffs) != len(cols):
                    continue

                row_data = []
                for p1_str, p2_str in payoffs:
                    row_data.append({
                        "p1": int(p1_str),
                        "p2": int(p2_str)
                    })

                matrix.append(row_data)

            if not matrix or not rows:
                return None

            return {
                "matrix": matrix,
                "rows": rows,
                "cols": cols,
                "size": len(rows)
            }

        except Exception as e:
            print(f"Error parsing Nash question: {e}")
            return None

    def compute_nash_equilibrium(self, game_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Compute Nash equilibrium using the actual algorithm.

        Args:
            game_data: Parsed game matrix

        Returns:
            {
                "has_equilibrium": bool,
                "equilibria": list of equilibrium points,
                "explanation": str
            }
        """
        from app.services.nash_equilibrium_service import find_nash_equilibrium_pure

        equilibria = find_nash_equilibrium_pure(game_data)
        has_eq = len(equilibria) > 0

        # Generate explanation
        if has_eq:
            eq_descriptions = []
            for eq in equilibria:
                row_name = eq['row_name']
                col_name = eq['col_name']
                p1 = eq['p1']
                p2 = eq['p2']
                eq_descriptions.append(
                    f"({row_name}, {col_name}) with payoffs ({p1}, {p2})"
                )

            explanation = f"Yes, there {'is' if len(equilibria) == 1 else 'are'} {len(equilibria)} pure strategy Nash equilibrium: {', '.join(eq_descriptions)}."
        else:
            explanation = "No, there is no pure strategy Nash equilibrium in this game."

        return {
            "has_equilibrium": has_eq,
            "equilibria": equilibria,
            "explanation": explanation,
            "count": len(equilibria)
        }

    def parse_minimax_question(self, question: str) -> Optional[Dict[str, Any]]:
        """
        Parse a Minimax/Alpha-Beta question and extract the tree structure.

        Example input:
        "For the given game tree below, what is the minimax value at the root?

        root: MAX children=A,B
        A: MIN children=C,D
        B: MIN children=E,F
        C: LEAF value=3
        D: LEAF value=5
        E: LEAF value=2
        F: LEAF value=9"

        Returns tree definition as string that can be parsed by game_theory_service
        """
        try:
            lines = question.strip().split('\n')

            # Extract lines that look like tree definitions
            tree_lines = []
            for line in lines:
                stripped = line.strip()
                # Look for pattern: "node: TYPE ..."
                if ':' in stripped and any(keyword in stripped.upper() for keyword in ['MAX', 'MIN', 'LEAF']):
                    tree_lines.append(stripped)

            if not tree_lines:
                return None

            tree_text = '\n'.join(tree_lines)
            return {"tree_text": tree_text}

        except Exception as e:
            print(f"Error parsing Minimax question: {e}")
            return None

    def compute_minimax(self, tree_data: Dict[str, Any], use_alpha_beta: bool = False) -> Dict[str, Any]:
        """
        Compute Minimax (with or without Alpha-Beta pruning).

        Args:
            tree_data: Parsed tree structure
            use_alpha_beta: Whether to use Alpha-Beta pruning (always True, but affects explanation)

        Returns:
            {
                "root_value": int,
                "nodes_visited": int,
                "explanation": str
            }
        """
        from app.services.game_theory_service import (
            parse_tree_definition,
            minimax_alpha_beta
        )

        tree_text = tree_data['tree_text']
        root_id, nodes = parse_tree_definition(tree_text)

        # The service only has minimax_alpha_beta implementation
        value, visited_leaves, trace = minimax_alpha_beta(nodes, root_id)

        if use_alpha_beta:
            explanation = f"The minimax value at the root is {value}. With Alpha-Beta pruning, {visited_leaves} leaf nodes were visited."
            return {
                "root_value": value,
                "nodes_visited": visited_leaves,
                "explanation": explanation,
                "algorithm": "alpha-beta"
            }
        else:
            explanation = f"The minimax value at the root is {value}. {visited_leaves} leaf nodes were visited."
            return {
                "root_value": value,
                "nodes_visited": visited_leaves,
                "explanation": explanation,
                "algorithm": "minimax"
            }

    def parse_csp_question(self, question: str) -> Optional[Dict[str, Any]]:
        """
        Parse a CSP Backtracking question.

        Example: Extract variables, domains, constraints, and partial assignment
        """
        # TODO: Implement CSP parsing
        # This would need to extract variables, domains, constraints
        return None

    def parse_strategy_selection_question(self, question: str) -> Optional[Dict[str, Any]]:
        """
        Parse a strategy selection question.

        Example input:
        "Ai un graf de colorat(8 noduri, 3 culori). Indica strategia de cautare cea mai potrivita."
        "For N-Queens with n=12, which search strategy is most suitable?"

        Returns:
        {
            "problem_type": "graph_coloring|n_queens|hanoi|knights_tour",
            "parameters": {"nodes": 8, "colors": 3} or {"n": 12},
            "question_type": "strategy_selection"
        }
        """
        try:
            q_lower = question.lower()

            # Detect problem type
            problem_type = None
            parameters = {}

            # Graph Coloring
            if 'graf' in q_lower or 'graph' in q_lower or 'colorat' in q_lower or 'coloring' in q_lower:
                problem_type = 'graph_coloring'

                # Extract nodes/vertices count
                nodes_match = re.search(
                    r'(\d+)\s*noduri|(\d+)\s*vertices|(\d+)\s*nodes', q_lower)
                if nodes_match:
                    parameters['nodes'] = int(nodes_match.group(
                        1) or nodes_match.group(2) or nodes_match.group(3))

                # Extract colors count
                colors_match = re.search(
                    r'(\d+)\s*culori|(\d+)\s*colors', q_lower)
                if colors_match:
                    parameters['colors'] = int(
                        colors_match.group(1) or colors_match.group(2))

            # N-Queens
            elif 'queen' in q_lower or 'dame' in q_lower:
                problem_type = 'n_queens'

                # Extract board size
                n_match = re.search(
                    r'n\s*=\s*(\d+)|(\d+)\s*queens|(\d+)\s*dame', q_lower)
                if n_match:
                    parameters['n'] = int(n_match.group(
                        1) or n_match.group(2) or n_match.group(3))

            # Tower of Hanoi
            elif 'hanoi' in q_lower or 'turnuri' in q_lower:
                problem_type = 'hanoi'

                # Extract number of disks
                disks_match = re.search(r'(\d+)\s*disc|(\d+)\s*disk', q_lower)
                if disks_match:
                    parameters['disks'] = int(
                        disks_match.group(1) or disks_match.group(2))

            # Knight's Tour
            elif 'knight' in q_lower or 'cal' in q_lower:
                problem_type = 'knights_tour'

                # Extract board size
                board_match = re.search(r'(\d+)\s*x\s*(\d+)', q_lower)
                if board_match:
                    parameters['rows'] = int(board_match.group(1))
                    parameters['cols'] = int(board_match.group(2))

            if problem_type:
                return {
                    'problem_type': problem_type,
                    'parameters': parameters,
                    'question_type': 'strategy_selection'
                }

            return None

        except Exception as e:
            print(f"Error parsing strategy selection question: {e}")
            return None

    def recommend_strategy(self, problem_data: Dict[str, Any], lang: str = 'en') -> Dict[str, Any]:
        """
        Recommend the most suitable search strategy for a given problem.

        Args:
            problem_data: Parsed problem information
            lang: Language code

        Returns:
            {
                "recommended_strategy": str,
                "reasoning": str,
                "alternative_strategies": list,
                "complexity_analysis": str
            }
        """
        problem_type = problem_data['problem_type']
        params = problem_data['parameters']

        if problem_type == 'graph_coloring':
            nodes = params.get('nodes', 0)
            colors = params.get('colors', 0)

            # Decision logic for graph coloring
            if nodes <= 4 and colors >= 3:
                strategy = 'Backtracking simplu'
                strategy_en = 'Simple Backtracking'
                reasoning_ro = f"Pentru un graf mic ({nodes} noduri) cu {colors} culori, backtracking-ul simplu este suficient. Spațiul de căutare este relativ mic."
                reasoning_en = f"For a small graph ({nodes} nodes) with {colors} colors, simple backtracking is sufficient. The search space is relatively small."
                alternatives_ro = [
                    'Forward Checking (FC)', 'Arc Consistency (AC-3)']
                alternatives_en = [
                    'Forward Checking (FC)', 'Arc Consistency (AC-3)']
                complexity_ro = f"Complexitate: O({colors}^{nodes}) în cel mai rău caz, dar practic mai mică datorită backtracking-ului."
                complexity_en = f"Complexity: O({colors}^{nodes}) in worst case, but practically smaller due to backtracking."

            elif nodes <= 10 and colors >= 3:
                strategy = 'Forward Checking (FC)'
                strategy_en = 'Forward Checking (FC)'
                reasoning_ro = f"Pentru {nodes} noduri și {colors} culori, Forward Checking reduce semnificativ spațiul de căutare prin eliminarea valorilor inconsistente din domenii după fiecare asignare."
                reasoning_en = f"For {nodes} nodes and {colors} colors, Forward Checking significantly reduces the search space by eliminating inconsistent values from domains after each assignment."
                alternatives_ro = [
                    'Backtracking cu MRV (Minimum Remaining Values)', 'Arc Consistency (AC-3)']
                alternatives_en = [
                    'Backtracking with MRV (Minimum Remaining Values)', 'Arc Consistency (AC-3)']
                complexity_ro = "Complexitate: Mai bună decât backtracking simplu, elimină ramuri imposibile devreme."
                complexity_en = "Complexity: Better than simple backtracking, eliminates impossible branches early."

            else:
                strategy = 'AC-3 (Arc Consistency) + MRV'
                strategy_en = 'AC-3 (Arc Consistency) + MRV'
                reasoning_ro = f"Pentru probleme mari ({nodes} noduri, {colors} culori), combinația AC-3 + MRV este optimă. AC-3 reduce domeniile înainte de căutare, iar MRV alege variabila cu cele mai puține valori rămase."
                reasoning_en = f"For large problems ({nodes} nodes, {colors} colors), the AC-3 + MRV combination is optimal. AC-3 reduces domains before search, and MRV chooses the variable with fewest remaining values."
                alternatives_ro = ['Forward Checking cu MRV',
                                   'Backtracking cu LCV (Least Constraining Value)']
                alternatives_en = ['Forward Checking with MRV',
                                   'Backtracking with LCV (Least Constraining Value)']
                complexity_ro = "Complexitate: AC-3 este O(ed³) unde e=muchii, d=dimensiune domeniu. Reduce dramatic spațiul de căutare."
                complexity_en = "Complexity: AC-3 is O(ed³) where e=edges, d=domain size. Dramatically reduces search space."

            return {
                "recommended_strategy": strategy if lang == 'ro' else strategy_en,
                "reasoning": reasoning_ro if lang == 'ro' else reasoning_en,
                "alternative_strategies": alternatives_ro if lang == 'ro' else alternatives_en,
                "complexity_analysis": complexity_ro if lang == 'ro' else complexity_en,
                "problem_size": f"{nodes} noduri, {colors} culori" if lang == 'ro' else f"{nodes} nodes, {colors} colors"
            }

        elif problem_type == 'n_queens':
            n = params.get('n', 0)

            if n <= 8:
                strategy = 'Backtracking simplu'
                strategy_en = 'Simple Backtracking'
                reasoning_ro = f"Pentru N-Queens cu n={n}, backtracking-ul clasic este eficient. Poate folosi reprezentare inteligentă (o damă pe coloană)."
                reasoning_en = f"For N-Queens with n={n}, classic backtracking is efficient. Can use smart representation (one queen per column)."
                alternatives_ro = ['Backtracking cu Forward Checking']
                alternatives_en = ['Backtracking with Forward Checking']
            else:
                strategy = 'Backtracking cu Forward Checking + MRV'
                strategy_en = 'Backtracking with Forward Checking + MRV'
                reasoning_ro = f"Pentru N-Queens cu n={n} (mare), Forward Checking + MRV reduce dramatic numărul de încercări prin eliminarea devreme a pozițiilor imposibile."
                reasoning_en = f"For N-Queens with n={n} (large), Forward Checking + MRV dramatically reduces the number of attempts by eliminating impossible positions early."
                alternatives_ro = [
                    'Algoritmul lui Warnsdorff (euristic)', 'Simulated Annealing']
                alternatives_en = [
                    'Warnsdorff Algorithm (heuristic)', 'Simulated Annealing']

            return {
                "recommended_strategy": strategy if lang == 'ro' else strategy_en,
                "reasoning": reasoning_ro if lang == 'ro' else reasoning_en,
                "alternative_strategies": alternatives_ro if lang == 'ro' else alternatives_en,
                "problem_size": f"n={n}"
            }

        elif problem_type == 'hanoi':
            disks = params.get('disks', 0)

            strategy = 'Recursiv / Divide et Impera'
            strategy_en = 'Recursive / Divide and Conquer'
            reasoning_ro = f"Pentru Turnurile lui Hanoi cu {disks} discuri, strategia recursivă este optimă și garantează soluția minimă (2^n - 1 = {2**disks - 1} mutări)."
            reasoning_en = f"For Tower of Hanoi with {disks} disks, the recursive strategy is optimal and guarantees the minimum solution (2^n - 1 = {2**disks - 1} moves)."
            alternatives_ro = [
                'Iterativ (folosind stiva)', 'BFS (pentru căutare generală)']
            alternatives_en = [
                'Iterative (using stack)', 'BFS (for general search)']

            return {
                "recommended_strategy": strategy if lang == 'ro' else strategy_en,
                "reasoning": reasoning_ro if lang == 'ro' else reasoning_en,
                "alternative_strategies": alternatives_ro if lang == 'ro' else alternatives_en,
                "problem_size": f"{disks} discuri" if lang == 'ro' else f"{disks} disks"
            }

        elif problem_type == 'knights_tour':
            rows = params.get('rows', 8)
            cols = params.get('cols', 8)

            if rows * cols <= 25:
                strategy = 'Backtracking cu euristică Warnsdorff'
                strategy_en = 'Backtracking with Warnsdorff heuristic'
                reasoning_ro = f"Pentru tabla {rows}x{cols}, euristică Warnsdorff (alege poziția cu cele mai puține mutări viitoare) găsește soluția rapid."
                reasoning_en = f"For a {rows}x{cols} board, Warnsdorff's heuristic (choose position with fewest onward moves) finds solution quickly."
            else:
                strategy = 'Divide et Impera sau euristică avansată'
                strategy_en = 'Divide and Conquer or advanced heuristic'
                reasoning_ro = f"Pentru tabla mare {rows}x{cols}, divide et impera sau euristici specializate sunt necesare."
                reasoning_en = f"For large board {rows}x{cols}, divide and conquer or specialized heuristics are needed."

            alternatives_ro = ['Backtracking simplu', 'Neural networks']
            alternatives_en = ['Simple backtracking', 'Neural networks']

            return {
                "recommended_strategy": strategy if lang == 'ro' else strategy_en,
                "reasoning": reasoning_ro if lang == 'ro' else reasoning_en,
                "alternative_strategies": alternatives_ro if lang == 'ro' else alternatives_en,
                "problem_size": f"{rows}x{cols}"
            }

        return {
            "error": "Unknown problem type"
        }

    def answer_question(self, question: str, lang: str = 'en') -> Dict[str, Any]:
        """
        Main entry point: Parse question, detect type, compute answer.

        Args:
            question: User's question with variable input
            lang: Language code ('en' or 'ro')

        Returns:
            {
                "success": bool,
                "answer_type": str,
                "answer": str (human-readable explanation),
                "data": dict (structured data),
                "error": str (if failed)
            }
        """
        question_type = self.detect_question_type(question)

        if question_type == 'nash':
            game_data = self.parse_nash_equilibrium_question(question)
            if game_data:
                result = self.compute_nash_equilibrium(game_data)

                # Generate bilingual explanation
                if lang == 'ro':
                    if result['has_equilibrium']:
                        answer = f"Da, există {result['count']} echilibru{'uri' if result['count'] > 1 else ''} Nash pur:\n"
                        for eq in result['equilibria']:
                            answer += f"\n• ({eq['row_name']}, {eq['col_name']}) cu câștigurile ({eq['p1']}, {eq['p2']})"
                    else:
                        answer = "Nu există echilibru Nash pur în acest joc."
                else:
                    answer = result['explanation']

                return {
                    "success": True,
                    "answer_type": "nash_equilibrium",
                    "answer": answer,
                    "data": result
                }
            else:
                return {
                    "success": False,
                    "error": "Could not parse game matrix from question" if lang == 'en' else "Nu am putut extrage matricea de joc din întrebare"
                }

        elif question_type == 'minimax':
            tree_data = self.parse_minimax_question(question)
            if tree_data:
                # Detect if Alpha-Beta is requested
                use_alpha_beta = 'alpha' in question.lower() or 'beta' in question.lower()
                result = self.compute_minimax(tree_data, use_alpha_beta)

                # Generate bilingual explanation
                if lang == 'ro':
                    answer = f"Valoarea minimax la rădăcină este {result['root_value']}. "
                    if use_alpha_beta:
                        answer += f"Cu tăierea Alpha-Beta, au fost vizitate {result['nodes_visited']} noduri frunză."
                    else:
                        answer += f"Au fost vizitate {result['nodes_visited']} noduri frunză."
                else:
                    answer = result['explanation']

                return {
                    "success": True,
                    "answer_type": "minimax",
                    "answer": answer,
                    "data": result
                }
            else:
                return {
                    "success": False,
                    "error": "Could not parse game tree from question" if lang == 'en' else "Nu am putut extrage arborele de joc din întrebare"
                }

        elif question_type == 'csp':
            return {
                "success": False,
                "error": "CSP parsing not yet implemented" if lang == 'en' else "Parsarea CSP nu este încă implementată"
            }

        elif question_type == 'strategy_selection':
            problem_data = self.parse_strategy_selection_question(question)
            if problem_data:
                result = self.recommend_strategy(problem_data, lang)

                if 'error' in result:
                    return {
                        "success": False,
                        "error": result['error']
                    }

                # Format answer
                if lang == 'ro':
                    answer = f"**Strategia recomandată:** {result['recommended_strategy']}\n\n"
                    answer += f"**Motivație:** {result['reasoning']}\n\n"
                    if result.get('alternative_strategies'):
                        answer += f"**Alternative:** {', '.join(result['alternative_strategies'])}\n\n"
                    if result.get('complexity_analysis'):
                        answer += f"**Complexitate:** {result['complexity_analysis']}"
                else:
                    answer = f"**Recommended Strategy:** {result['recommended_strategy']}\n\n"
                    answer += f"**Reasoning:** {result['reasoning']}\n\n"
                    if result.get('alternative_strategies'):
                        answer += f"**Alternatives:** {', '.join(result['alternative_strategies'])}\n\n"
                    if result.get('complexity_analysis'):
                        answer += f"**Complexity:** {result['complexity_analysis']}"

                return {
                    "success": True,
                    "answer_type": "strategy_selection",
                    "answer": answer,
                    "data": result
                }
            else:
                return {
                    "success": False,
                    "error": "Could not parse problem from question" if lang == 'en' else "Nu am putut extrage problema din întrebare"
                }

        else:
            return {
                "success": False,
                "error": "Question type not recognized or not supported for computation" if lang == 'en' else "Tipul întrebării nu este recunoscut sau nu este suportat pentru calcul"
            }


# Global instance
ai_calculator = AICalculatorService()
