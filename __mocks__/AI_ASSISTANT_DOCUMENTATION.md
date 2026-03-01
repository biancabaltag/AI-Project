# AI Assistant - Computational Question Answering System

## Overview

AI Assistant acum poate **calcula efectiv răspunsuri** folosind algoritmii implementați în backend, nu doar să ofere explicații generale. Sistemul detectează automat dacă o întrebare conține input variabil (matrice de joc, arbore, parametri problemă) și execută algoritmul corespunzător.

## Supported Question Types

### 1. Nash Equilibrium (Pure Strategy)

**Capability:** Parsează matricea de joc și calculează echilibrele Nash pure.

**Example Questions:**

```
English:
"For the given game in normal form below, is there a pure strategy Nash equilibrium? If yes, what is it?

         X         Y
A    (4,10)    (9,7)
B    (7,7)     (7,3)"

Romanian:
"Pentru jocul următor în formă normală, există echilibru Nash pur? Dacă da, care este?

         X         Y
A    (4,10)    (9,7)
B    (7,7)     (7,3)"
```

**Output:**
- Detectează dacă există echilibre Nash pure
- Identifică toate echilibrele (dacă există)
- Returnează coordonatele și payoff-urile

**Algorithm Used:** `nash_equilibrium_service.find_nash_equilibrium_pure()`

---

### 2. Minimax & Alpha-Beta Pruning

**Capability:** Parsează arborele de joc și calculează valoarea minimax.

**Example Questions:**

```
English:
"For the given game tree below, what is the minimax value at the root?

root: MAX children=A,B
A: MIN children=C,D
B: MIN children=E,F
C: LEAF value=3
D: LEAF value=5
E: LEAF value=2
F: LEAF value=9"

With Alpha-Beta:
"For the given game tree below, what is the minimax value using alpha-beta pruning?
[same tree definition]"
```

**Output:**
- Valoarea minimax la rădăcină
- Număr de noduri frunză vizitate
- Explicație detaliată

**Algorithm Used:** `game_theory_service.minimax_alpha_beta()`

---

### 3. Strategy Selection (NEW!)

**Capability:** Recomandă strategia de căutare optimă pentru o problemă dată.

**Supported Problems:**
- **Graph Coloring** - recomandă între: Backtracking simplu, Forward Checking, AC-3 + MRV
- **N-Queens** - recomandă între: Backtracking simplu, Backtracking + FC + MRV
- **Tower of Hanoi** - recomandă: Recursiv / Divide et Impera
- **Knight's Tour** - recomandă: Backtracking cu euristică Warnsdorff

**Example Questions:**

```
Romanian:
"Ai un graf de colorat(8 noduri, 3 culori). Indica strategia de cautare cea mai potrivita."
"Pentru N-Queens cu n=12, care este strategia cea mai potrivită?"

English:
"You have a graph coloring problem with 15 nodes and 4 colors. What is the most suitable search strategy?"
"For N-Queens with n=12, which search strategy is most suitable?"
```

**Output:**
- Strategia recomandată
- Motivație bazată pe dimensiunea problemei
- Strategii alternative
- Analiză de complexitate

**Decision Logic:**

#### Graph Coloring:
- **Small (≤4 nodes):** Simple Backtracking
- **Medium (5-10 nodes):** Forward Checking (FC)
- **Large (>10 nodes):** AC-3 + MRV

#### N-Queens:
- **Small (n≤8):** Simple Backtracking
- **Large (n>8):** Backtracking + FC + MRV

---

## API Endpoints

### `/api/ai/answer` (Enhanced)

**Method:** POST

**Request Body:**
```json
{
  "question": "Your question with variable input",
  "answer_type": "detailed" | "brief",
  "lang": "en" | "ro"
}
```

**Response (Computational):**
```json
{
  "question": "...",
  "answer": "Human-readable explanation",
  "answer_type": "nash_equilibrium|minimax|strategy_selection",
  "computed_data": {
    // Structured computation results
  },
  "confidence": 0.95,
  "confidence_level": "high",
  "status": "computed",
  "is_computational": true
}
```

**Response (Educational):**
```json
{
  "question": "...",
  "answer": "General explanation",
  "answer_type": "detailed",
  "confidence": 0.85,
  "status": "success",
  "is_computational": false
}
```

### `/api/ai/compute` (New Dedicated Endpoint)

**Method:** POST

**Request Body:**
```json
{
  "question": "Computational question with input",
  "lang": "en" | "ro"
}
```

**Response:**
```json
{
  "success": true,
  "answer": "Detailed explanation",
  "data": {
    // Algorithm-specific results
  },
  "answer_type": "nash_equilibrium|minimax|strategy_selection"
}
```

---

## Implementation Architecture

### Backend Structure

```
backend/app/services/
├── ai_calculator_service.py    # NEW: Main computational engine
│   ├── detect_question_type()
│   ├── parse_nash_equilibrium_question()
│   ├── parse_minimax_question()
│   ├── parse_strategy_selection_question()
│   ├── compute_nash_equilibrium()
│   ├── compute_minimax()
│   ├── recommend_strategy()
│   └── answer_question()
│
├── nash_equilibrium_service.py
├── game_theory_service.py
└── ai_answer_service.py        # Kept for educational answers
```

### Frontend Integration

AI Assistant page (`frontend/app.js`) automatically:
1. Sends user question to `/api/ai/answer` with current language
2. Backend detects if question has computational input
3. If yes → executes algorithm and returns calculated answer
4. If no → returns educational explanation
5. Frontend displays answer with formatting (bold, paragraphs)

---

## Usage Examples

### Example 1: Nash Equilibrium

**Input:**
```
For the given game in normal form below, is there a pure strategy Nash equilibrium?

         X         Y
A    (4,10)    (9,7)
B    (7,7)     (7,3)
```

**Output:**
```
Yes, there is 1 pure strategy Nash equilibrium: (B, X) with payoffs (7, 7).
```

**Data:**
```json
{
  "has_equilibrium": true,
  "count": 1,
  "equilibria": [
    {
      "row": 1,
      "col": 0,
      "row_name": "B",
      "col_name": "X",
      "p1": 7,
      "p2": 7
    }
  ]
}
```

---

### Example 2: Strategy Selection

**Input (Romanian):**
```
Ai un graf de colorat(8 noduri, 3 culori). Indica strategia de cautare cea mai potrivita.
```

**Output:**
```
Strategia recomandată: Forward Checking (FC)

Motivație: Pentru 8 noduri și 3 culori, Forward Checking reduce semnificativ 
spațiul de căutare prin eliminarea valorilor inconsistente din domenii după 
fiecare asignare.

Alternative: Backtracking cu MRV (Minimum Remaining Values), Arc Consistency (AC-3)

Complexitate: Mai bună decât backtracking simplu, elimină ramuri imposibile devreme.
```

---

## Testing

Run test suite:
```bash
cd "d:\Proiect AI\AI-Project"
python test_ai_calculator.py
```

Tests included:
- ✅ Nash Equilibrium (English & Romanian)
- ✅ Minimax basic
- ✅ Minimax with Alpha-Beta
- ✅ Strategy Selection (Graph Coloring)
- ✅ Strategy Selection (N-Queens)
- ✅ Large problem instances
- ✅ General questions (fallback to educational answers)

---

## Future Enhancements

### Planned Features:
1. **CSP Backtracking Questions**
   - Parse variables, domains, constraints
   - Execute FC, MRV, AC-3
   - Return variable assignments

2. **Search Path Questions**
   - Parse graph/tree structure
   - Execute BFS/DFS/A*
   - Return path and visited nodes

3. **PDF Input Support**
   - Extract matrices/trees from uploaded PDFs
   - Process handwritten diagrams (OCR)

4. **Multi-step Solutions**
   - Show step-by-step execution
   - Visualize algorithm progress

---

## Configuration

### Supported Languages:
- English (`en`)
- Romanian (`ro`)

### Detection Keywords:

**Nash Equilibrium:**
- Keywords: nash, equilibrium, normal form, game matrix
- Required: Payoff matrix in format `(p1, p2)`

**Minimax:**
- Keywords: minimax, alpha-beta, game tree
- Required: Tree definition with `NODE: TYPE children=...` or `LEAF value=X`

**Strategy Selection:**
- Keywords: strategie/strategy + potrivit/suitable/best/optim
- Problem types: graf/graph, colorat/coloring, queens/dame, hanoi, knight/cal

---

## Error Handling

### Common Errors:

**"Could not parse game matrix from question"**
- Solution: Ensure matrix format matches example (with parentheses and commas)

**"Could not parse game tree from question"**
- Solution: Use format `node: MAX/MIN/LEAF children=A,B` or `value=X`

**"Question type not recognized"**
- Solution: Include detection keywords or provide clearer input format

---

## Performance

- **Nash Equilibrium:** O(n²) for n×n matrix
- **Minimax:** O(b^d) where b=branching, d=depth (with Alpha-Beta: ~O(b^(d/2)))
- **Strategy Recommendation:** O(1) - rule-based

All computations complete in <100ms for typical problem sizes.

---

## Changelog

### Version 1.0 (January 2026)
- ✅ Initial implementation
- ✅ Nash Equilibrium computation
- ✅ Minimax/Alpha-Beta computation
- ✅ Strategy selection recommendations
- ✅ Bilingual support (EN/RO)
- ✅ Frontend integration with markdown formatting

---

## Credits

Developed for **SmarTest AI Evaluator** project by:
- Chelba Sergiu-Mihai
- Efros Ciprian
- Baltag Bianca-Teodora
- Munteanu Ștefan

AI Assistant: GitHub Copilot (Claude Sonnet 4.5)
