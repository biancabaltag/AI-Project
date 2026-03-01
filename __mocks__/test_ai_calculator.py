"""Test script for AI Calculator Service"""

from app.services.ai_calculator_service import ai_calculator
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))


# Test 1: Nash Equilibrium Question
print("=" * 80)
print("TEST 1: Nash Equilibrium")
print("=" * 80)

nash_question = """For the given game in normal form below, is there a pure strategy Nash equilibrium? If yes, what is it (are they)?
Jucător 1 (rânduri) vs Jucător 2 (coloane)

         X         Y
A    (4,10)    (9,7)
B    (7,7)     (7,3)
"""

result = ai_calculator.answer_question(nash_question, lang='en')
print(f"Success: {result['success']}")
print(f"Answer Type: {result.get('answer_type', 'N/A')}")
print(f"Answer: {result.get('answer', result.get('error'))}")
if 'data' in result:
    print(f"Has equilibrium: {result['data']['has_equilibrium']}")
    print(f"Count: {result['data']['count']}")
    print(f"Equilibria: {result['data']['equilibria']}")

print("\n")

# Test 2: Same question in Romanian
print("=" * 80)
print("TEST 2: Nash Equilibrium (Romanian)")
print("=" * 80)

result_ro = ai_calculator.answer_question(nash_question, lang='ro')
print(f"Succes: {result_ro['success']}")
print(f"Răspuns: {result_ro.get('answer', result_ro.get('error'))}")

print("\n")

# Test 3: Minimax Question
print("=" * 80)
print("TEST 3: Minimax")
print("=" * 80)

minimax_question = """For the given game tree below, what is the minimax value at the root?

root: MAX children=A,B
A: MIN children=C,D
B: MIN children=E,F
C: LEAF value=3
D: LEAF value=5
E: LEAF value=2
F: LEAF value=9
"""

result_minimax = ai_calculator.answer_question(minimax_question, lang='en')
print(f"Success: {result_minimax['success']}")
print(f"Answer Type: {result_minimax.get('answer_type', 'N/A')}")
print(f"Answer: {result_minimax.get('answer', result_minimax.get('error'))}")
if 'data' in result_minimax:
    print(f"Root value: {result_minimax['data']['root_value']}")
    print(f"Nodes visited: {result_minimax['data']['nodes_visited']}")

print("\n")

# Test 4: Minimax with Alpha-Beta
print("=" * 80)
print("TEST 4: Minimax with Alpha-Beta Pruning")
print("=" * 80)

alphabeta_question = """For the given game tree below, what is the minimax value using alpha-beta pruning?

root: MAX children=A,B
A: MIN children=C,D
B: MIN children=E,F
C: LEAF value=3
D: LEAF value=5
E: LEAF value=2
F: LEAF value=9
"""

result_ab = ai_calculator.answer_question(alphabeta_question, lang='en')
print(f"Success: {result_ab['success']}")
print(f"Answer: {result_ab.get('answer', result_ab.get('error'))}")

print("\n")

# Test 5: Strategy Selection - Graph Coloring (Romanian)
print("=" * 80)
print("TEST 5: Strategy Selection - Graph Coloring (Romanian)")
print("=" * 80)

strategy_question_ro = "Ai un graf de colorat(8 noduri, 3 culori). Indica strategia de cautare cea mai potrivita."
result_strategy = ai_calculator.answer_question(
    strategy_question_ro, lang='ro')
print(f"Succes: {result_strategy['success']}")
print(f"Tip răspuns: {result_strategy.get('answer_type', 'N/A')}")
print(
    f"\nRăspuns:\n{result_strategy.get('answer', result_strategy.get('error'))}")
if 'data' in result_strategy:
    print(
        f"\nStrategie recomandată: {result_strategy['data']['recommended_strategy']}")

print("\n")

# Test 6: Strategy Selection - N-Queens
print("=" * 80)
print("TEST 6: Strategy Selection - N-Queens")
print("=" * 80)

nqueens_question = "For N-Queens with n=12, which search strategy is most suitable?"
result_nqueens = ai_calculator.answer_question(nqueens_question, lang='en')
print(f"Success: {result_nqueens['success']}")
print(
    f"\nAnswer:\n{result_nqueens.get('answer', result_nqueens.get('error'))}")

print("\n")

# Test 7: Strategy Selection - Graph Coloring Large
print("=" * 80)
print("TEST 7: Strategy Selection - Large Graph Coloring")
print("=" * 80)

large_graph_question = "You have a graph coloring problem with 15 nodes and 4 colors. What is the most suitable search strategy?"
result_large = ai_calculator.answer_question(large_graph_question, lang='en')
print(f"Success: {result_large['success']}")
print(f"\nAnswer:\n{result_large.get('answer', result_large.get('error'))}")

print("\n")

# Test 8: Invalid/General Question
print("=" * 80)
print("TEST 8: General Question (No Computation)")
print("=" * 80)

general_question = "What is the minimax algorithm?"
result_general = ai_calculator.answer_question(general_question, lang='en')
print(f"Success: {result_general['success']}")
print(f"Answer: {result_general.get('answer', result_general.get('error'))}")

print("\n" + "=" * 80)
print("Tests completed!")
print("=" * 80)
