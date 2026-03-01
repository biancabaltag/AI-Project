# Documentație colosală – SmarTest AI Evaluator
**Autori (perspectivă narativă):** Chelba Sergiu-Mihai, Efros Ciprian, Baltag Bianca-Teodora, Munteanu Ștefan  \
**Agent tehnic:** GitHub Copilot (GPT-5.1-Codex-Max (Preview))  \
**Data:** 15 decembrie 2025

---
## 1) Viziune, motivație și amploarea efortului
- Am urmărit să construim un evaluator interactiv care să acopere Search, CSP și Game Theory, cu generare de probleme, evaluare automată și explicații bilingve. Totul trebuia să fie reproductibil, auditabil și rezilient la halucinațiile modelelor.
- Am separat strict „adevărul” (calcul determinist în backend) de „narațiune” (texte generate/variate cu ajutorul AI). A fost nevoie de prompturi foarte complexe, explicite și clare pentru a impune modelelor formate JSON stabile și pentru a preveni text extra.
- Am lucrat incremental: fiecare modul (Hanoi, NQueens, BFS/DFS, Minimax, Nash) a primit contracte proprii, validări și UI dedicată. Fiecare etapă a inclus sesiuni de promptare, colectare de eșecuri, întărirea validărilor și re-testare.

## 2) Echipă și stil de execuție
- Autorii au împărțit munca pe verticale: generatoare de probleme, algoritmi de evaluare, scoring, UX bilingv, stabilitate frontend/backend.
- Flux de lucru: definire contract → promptare AI cu exemple pozitive/negative → capturare eșecuri → validări server → integrare UI → testare manuală/automată ușoară → commit/push.
- Am păstrat branch dedicat (`feature/ai-question-answering`) și am refuzat să lăsăm AI să dicteze structura datelor; tot ce e logică critică se calculează server-side.

## 3) Arhitectură tehnică (panoramă)
- **Frontend:** SPA vanilla JS (index.html, app.js), router intern, limbă în localStorage, module: Search Problems, Game Theory (Minimax + varied), Nash Equilibrium, Ask AI (mock). Fără framework-uri pentru a păstra controlul asupra DOM și a elimină dependențe.
- **Backend:** Flask cu blueprint `/api`; rute de generare și evaluare separate; servicii dedicate: `game_theory_service`, `nash_equilibrium_service`, `scoring_service`, generatoare varied (Hanoi, NQueens, BFS/DFS). Servește static + fallback către `index.html`.
- **Date și contracte:** JSON strict; chei stabile (`problem_key`, `lang`, `tree`, `game_matrix`, `user_answer_key`, `user_explanation`). UI folosește doar cheile locale pentru logică; textul AI este decorativ.
- **Scoring:** serviciu comun; 60p bază pentru răspuns corect + bonus justificare (similaritate Jaccard^1.5 + cuvinte cheie, plafon 10p) → 0–100.
- **Securitate și reziliență:** valori ±∞ serializate ca string, sanitizare text, fallback determinist când AI deviază, stateless end-to-end.

## 4) Principii de prompting și lecții învățate
- **Prescripție dură:** am listat câmpurile, tipurile, limitele și am spus explicit „nu adăuga alt text”. Fără asta, AI injecta proză sau schimba ordinea cheilor.
- **Exemple negative:** „Nu genera 5 opțiuni, doar 4”; „Nu schimba cheile `has_eq`/`no_eq`”; „Nu răspunde în altă limbă”.
- **Reducerea libertății:** pentru NQueens și Minimax nu am cerut răspunsul AI; backend calculează și AI doar formulează întrebare/variații de text.
- **Fallback:** când AI claca (chei inversate, valori float, limbi mixte), backend regenera sau corecta; UI ignora etichetele AI pentru logică.
- **Amploarea prompting-ului:** zeci de iterări pe fiecare tip de item până la consistență; validări automate pe forma JSON înainte de a ajunge în UI.

## 5) Generatoare Search & CSP (Hanoi, NQueens, BFS/DFS)
- **Hanoi:** instanțe parametrizate (discuri, constrângeri). Prompturi cer formatare strictă a stivelor și ordinii mutărilor. Backend verifică legalitatea (disc mare peste mic) și lungimea minimă. AI a fost corect doar după interdicții clare („nu sări un disc”, „nu rearanja finalul”).
- **NQueens:** întrebări despre existența soluțiilor și număr de soluții. Pentru N=2,3 modelele greșeau; am mutat calculul în backend și AI livrează doar textul întrebării. Cheile MCQ rămân locale.
- **BFS/DFS/Heuristici:** itemi varied despre frontieră, costuri și admisibilitate. Prompturile au subliniat „nu confunda g(n) cu h(n)”. Când AI a amestecat conceptele, am injectat opțiuni generate manual și am lăsat AI să varieze doar enunțul.
- **Observații:** pentru Search, AI avea tendința să adauge povești; am tăiat orice text ne-JSON și am păstrat doar câmpurile permise.

## 6) Modul Game Theory – întrebări variate
- Set de ~1500 itemi rotabili (payoff-uri, dominanță, strategii mixte simple). AI generează variații de text, backend decide răspunsul corect.
- Promptul a cerut „exact N opțiuni, chei stabilite, fără explicație, respectă limba {ro,en}”. Am reiterat „nu adăuga opțiuni suplimentare” pentru că modelele livrau 5-6 variante.
- Scoring: 60p bază + bonus justificare; UI afișează breakdown și explicația de aur.
- Lecție: cheile sunt sursa de adevăr, textul e cosmetic.

## 7) Minimax & Alpha-Beta – detaliere algoritmică
- **Model:** arbore text cu etichete MAX/MIN/LEAF, alternare garantată, valori întregi la frunze.
- **Valoare nod:**
	$$
		ext{Val}(n) = \begin{cases}
	\max_{c \in children(n)} \text{Val}(c), & n=MAX \\
	\min_{c \in children(n)} \text{Val}(c), & n=MIN \\
	v(n), & n=LEAF
	\end{cases}
	$$
- **Alpha-Beta:** menținem (α, β); tăiem când β ≤ α; contorizăm frunzele evaluate; trasa păstrează actualizările α/β pentru transparență și audit.
- **Prompturi:** „Returnează doar valoarea rădăcinii și numărul de frunze vizitate; nu descrie algoritmul.” Fără această frază, AI scria paragrafe întregi.
- **UI:** mod numeric (user calculează) + mod varied (MCQ). Evaluator custom permite lipirea unui arbore text și obținerea valorii + trasei.
- **Eșecuri AI:** valori float/out-of-range → validator numeric + regenerare; text extra → tăiat la parsare.

## 8) Nash Equilibrium (strategii pure) – generator, detectare, UX
- **Generator:** matrici 2x2/3x3, payoff-uri moderate; etichete de rând/coloană stabile.
- **Detectare:** celula (i,j) e Nash dacă P1 e maxim pe coloană și P2 maxim pe rând. Se listează toate echilibrele.
- **Evaluare:** user alege `has_eq`/`no_eq` + justificare. Backend compară cu detectarea proprie; nu depinde de textul AI.
- **Scoring:** 60% dacă verdict corect; până la 40% bonus (similaritate Jaccard^1.5 + cuvinte cheie, plafon 10p). Total max 100.
- **Bilingv:** `lang` propagat; întrebări și explicații în limba cerută; UI re-render pe schimbare de limbă.
- **Eșecuri AI:** inversarea cheilor; am înghețat contractul în backend și am ignorat cheile propuse de AI.

## 9) Sistemul de scoring și justificări – motivație și formule
- **Funcție:** `calculate_dynamic_score` → `(score_percent, breakdown)`.
- **Formulă:**
	$$
		ext{Score} = \begin{cases}
	60 + 30 \cdot \text{sim}^{1.5} + \min(2k, 10), & \text{dacă răspuns corect} \\
	0, & \text{dacă răspuns greșit}
	\end{cases}
	$$
	`sim` = Jaccard pe cuvinte curate, `k` = număr cuvinte cheie.
- **Obiectiv:** să nu răsplătim ghicitul; fără justificare rămâi la 60, cu justificare bună urci spre 100.
- **Robustețe:** lower-case, eliminare stopwords, input gol tratat; ±∞ serializat ca string în trase.

## 10) Bilingv și UX – disciplină de implementare
- Traduceri centralizate; limbă în localStorage; re-render complet al paginii la schimbare; mesajele de eroare/succes și placeholder-ele se schimbă sincron.
- Backend conștient de limbă: toate rutele acceptă `lang` și întorc textul în aceeași limbă.
- Home are carduri distincte pentru Search, Game Theory, Nash; Ask AI rămâne mock pentru a evita halucinații.
- Validări locale pentru selecții și input; stări clare (loading/succes/eroare/scor).

## 11) Fluxuri end-to-end (detaliate)
- **Generare problemă:** UI → `/questions/generate/*` cu `lang`; backend produce problemă + `problem_key` + explicație de aur; UI reține cheia și redă enunțul.
- **Evaluare răspuns:** UI trimite răspuns + justificare; backend validează, calculează scor și întoarce `is_correct`, `score_percent`, `golden_explanation`, răspunsul corect textual.
- **Stateless:** tot contextul e în request/response; nu stocăm sesiuni sau progres.

## 12) Jurnal de eșecuri AI și cum le-am corectat
- Chei MCQ inversate (`has_eq`/`no_eq`) → contract înghețat în backend, UI folosește doar cheile locale.
- Valori float la Minimax → validator numeric + regenerare.
- Limbă amestecată (ro/en) → re-render forțat la schimbare, traduceri centralizate.
- Opțiuni în număr greșit (5 în loc de 4) → filtrare și regenerare pe backend.
- Text liber în câmpuri structurate → sanitizare și aruncare de răspuns.

## 13) Testare și validare
- **Manual:** arbori Minimax cu/ fără tăieri; Nash 2x2/3x3 cu și fără echilibru; NQueens N=2..8; Hanoi cu discuri variabile.
- **Automat ușor:** `node -c frontend/app.js` pentru sintaxă JS; `python run.py` local pentru validare rutare și importuri.
- **Cazuri negative validate:** răspuns greșit → 0; răspuns corect fără justificare → 60; justificare bogată → 100.

## 14) Decizii tehnice
- PyTorch pin relaxat `torch>=2.6.0,<3.0.0` (compatibil Python 3.13).
- JSON safety: ±∞ serializat ca string în trasă alpha-beta (evităm `Infinity`/`NaN`).
- Contracte API stabile; UI nu depinde de textul AI pentru logică.
- Router intern minimalist; backend servește `index.html` pe orice rută.

## 15) Stare livrare
- Branch: `feature/ai-question-answering` (commit `6009be6`) push-uit.
- Module funcționale: Search, Hanoi, NQueens, Game Theory (Minimax + varied), Nash Equilibrium.
- Bilingv complet; scoruri și explicații coerente; UI stabilă.

## 16) Roadmap și munca rămasă
- Teste unitare dedicate pentru Minimax și Nash; fuzzing pe inputuri anormale.
- Nash cu strategii mixte și matrici 4x4/5x5; vizualizare grafică a payoff-urilor.
- Selector de dificultate pentru arborii Minimax; export/raportare scoruri și istoric.
- Integrare controlată a unui model AI pentru feedback narativ suplimentar (numai text, fără rol decizional).

---
Document amplu, din perspectiva autorilor, detaliind prompturile, controalele, algoritmii și disciplina tehnică aplicată pentru a gestiona o muncă titanica într-un proiect AI educațional.
