// ========== GLOBAL UTILITIES ==========

// PDF Download Utilities
const PDFUtils = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',

    /**
     * Download question as PDF
     */
    async downloadQuestionPDF(questionData, lang = 'en') {
        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/download-pdf`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question_data: questionData, lang })
            });

            if (!response.ok) throw new Error('Failed to download question PDF');

            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `smartest_question_${questionData.problem_key || 'question'}.pdf`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);

            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.success('Question PDF downloaded successfully!');
            }
        } catch (error) {
            console.error('PDF Download Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Failed to download question PDF.');
            }
        }
    },

    /**
     * Download evaluation result as PDF
     */
    async downloadEvaluationPDF(questionData, userAnswer, evaluation, lang = 'en') {
        try {
            const response = await fetch(`${this.API_BASE_URL}/evaluations/download-pdf`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    question_data: questionData,
                    user_answer: userAnswer,
                    evaluation: evaluation,
                    lang
                })
            });

            if (!response.ok) throw new Error('Failed to download evaluation PDF');

            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `smartest_evaluation_${questionData.problem_key || 'evaluation'}.pdf`;
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);

            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.success('Evaluation PDF downloaded successfully!');
            }
        } catch (error) {
            console.error('PDF Download Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Failed to download evaluation PDF.');
            }
        }
    },

    /**
     * Upload PDF answer and parse it
     */
    async uploadAnswerPDF(file, questionType = 'general') {
        try {
            const formData = new FormData();
            formData.append('file', file);
            formData.append('question_type', questionType);

            const response = await fetch(`${this.API_BASE_URL}/answers/upload-pdf`, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                const errorData = await response.json();
                throw new Error(errorData.error || 'Failed to upload PDF');
            }

            const result = await response.json();

            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.success('PDF answer parsed successfully!');
            }

            return result;
        } catch (error) {
            console.error('PDF Upload Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error(error.message || 'Failed to upload PDF.');
            }
            throw error;
        }
    }
};

// ========== HOME PAGE ==========

// Home Page Component - Language & Menu Selection
const HomePage = {
    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "SmarTest AI Evaluator",
                welcome: "Welcome! Select your language and choose a topic below.",
                language: "Language:",
                aiTypesTitle: "AI Types",
                aiTypesDesc: "Reactive Machines, Limited Memory, Theory of Mind, Self-Aware",
                aiTypesBtn: "Go to AI Types",
                krTitle: "Knowledge Representation",
                krDesc: "Taxonomies, Semantic Networks, Ontologies, Semantic Web",
                krBtn: "Go to Knowledge Representation",
                searchTitle: "Search Problems",
                searchDesc: "N-Queens, Hanoi, Graph Coloring, Knight's Tour, Truck Loading",
                searchBtn: "Go to Search Problems",
                nashTitle: "Nash Equilibrium",
                nashDesc: "Pure Strategy Nash Equilibria in Normal Form Games",
                nashBtn: "Go to Nash Equilibrium",
                gameTitle: "Game Theory",
                gameDesc: "Minimax, Alpha-Beta Pruning & Game Tree Analysis",
                gameBtn: "Go to Game Theory",
                cspTitle: "CSP Backtracking",
                cspDesc: "Constraint Satisfaction with FC, MRV & AC-3",
                cspBtn: "Go to CSP Backtracking"
            },
            ro: {
                title: "SmarTest AI Evaluator",
                welcome: "Bine ai venit! Selectează limba și alege un subiect mai jos.",
                language: "Limbă:",
                aiTypesTitle: "Tipuri de AI",
                aiTypesDesc: "Mașini Reactive, Memorie Limitată, Teoria Minții, Auto-Conștient",
                aiTypesBtn: "Mergi la Tipuri de AI",
                krTitle: "Reprezentarea Cunoașterii",
                krDesc: "Taxonomii, Rețele Semantice, Ontologii, Web Semantic",
                krBtn: "Mergi la Reprezentarea Cunoașterii",
                searchTitle: "Probleme de Căutare",
                searchDesc: "N-Queens, Hanoi, Colorarea Grafurilor, Turul Calului, Încărcarea Camionului",
                searchBtn: "Mergi la Probleme de Căutare",
                nashTitle: "Echilibru Nash",
                nashDesc: "Echilibru Nash cu Strategie Pură în Jocuri în Formă Normală",
                nashBtn: "Mergi la Echilibru Nash",
                gameTitle: "Teoria Jocurilor",
                gameDesc: "Minimax, Alpha-Beta Pruning & Analiza Arborelui de Joc",
                gameBtn: "Mergi la Teoria Jocurilor",
                cspTitle: "CSP Backtracking",
                cspDesc: "Satisfacerea Constrângerilor cu FC, MRV & AC-3",
                cspBtn: "Mergi la CSP Backtracking"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <p style="font-size: 16px; color: #555; margin: 20px 0;">${t.welcome}</p>
                
                <div class="controls">
                    <label for="home-lang-select">${t.language}</label>
                    <select id="home-lang-select" style="padding: 8px; font-size: 16px;">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                </div>

                <div style="margin-top: 40px; display: flex; gap: 20px; flex-wrap: wrap;">
                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #8e44ad; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #8e44ad; margin: 0 0 10px 0;">🤖 ${t.aiTypesTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.aiTypesDesc}</p>
                        <button id="ai-types-btn" class="btn" style="margin-top: 10px; background: #8e44ad; color: white;">${t.aiTypesBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #16a085; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #16a085; margin: 0 0 10px 0;">🧠 ${t.krTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.krDesc}</p>
                        <button id="kr-btn" class="btn" style="margin-top: 10px; background: #16a085; color: white;">${t.krBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #3498db; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #3498db; margin: 0 0 10px 0;">🔍 ${t.searchTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.searchDesc}</p>
                        <button id="search-btn" class="btn btn-primary" style="margin-top: 10px;">${t.searchBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #e74c3c; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #ff3333 !important; margin: 0 0 10px 0;">⚖️ ${t.nashTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.nashDesc}</p>
                        <button id="nash-btn" class="btn btn-danger" style="margin-top: 10px;">${t.nashBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #27ae60; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #27ae60; margin: 0 0 10px 0;">🎮 ${t.gameTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.gameDesc}</p>
                        <button id="gametheory-btn" class="btn btn-success" style="margin-top: 10px;">${t.gameBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #f39c12; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #f39c12; margin: 0 0 10px 0;">🧩 ${t.cspTitle}</h3>
                        <p style="color: #555; margin: 10px 0;">${t.cspDesc}</p>
                        <button id="csp-btn" class="btn btn-warning" style="margin-top: 10px;">${t.cspBtn}</button>
                    </div>

                    <div class="menu-card" style="flex: 1; min-width: 250px; padding: 30px; border: 2px solid #9b59b6; border-radius: 8px; text-align: center; cursor: pointer; background: #ecf0f1; transition: 0.3s;">
                        <h3 style="color: #9b59b6; margin: 0 0 10px 0;">📝 Test Generator</h3>
                        <p style="color: #555; margin: 10px 0;">Generate comprehensive tests with questions from all topics</p>
                        <button id="test-gen-btn" class="btn" style="margin-top: 10px; background: #9b59b6; color: white;">Generate Complete Test</button>
                    </div>

                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const aiTypesBtn = document.getElementById('ai-types-btn');
        const krBtn = document.getElementById('kr-btn');
        const searchBtn = document.getElementById('search-btn');
        const gametheoryBtn = document.getElementById('gametheory-btn');
        const nashBtn = document.getElementById('nash-btn');
        const cspBtn = document.getElementById('csp-btn');
        const testGenBtn = document.getElementById('test-gen-btn');
        const langSelect = document.getElementById('home-lang-select');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }

        if (aiTypesBtn) {
            aiTypesBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/ai-types';
            });
        }

        if (krBtn) {
            krBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/knowledge-representation';
            });
        }

        if (searchBtn) {
            searchBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/search-problems';
            });
        }

        if (gametheoryBtn) {
            gametheoryBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/game-theory';
            });
        }

        if (nashBtn) {
            nashBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/nash-equilibrium';
            });
        }

        if (cspBtn) {
            cspBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/csp-backtracking';
            });
        }

        if (testGenBtn) {
            testGenBtn.addEventListener('click', () => {
                localStorage.setItem('selectedLang', document.getElementById('home-lang-select').value);
                window.location.hash = '#/test-generator';
            });
        }
    }
};

// Catalog Page: show all question types

// AI Types Page Component
const AITypesPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentQuestionKey: '',
    currentQuestionData: null,

    escapeHtml(text) {
        if (text === null || text === undefined) {
            return '';
        }
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "AI Types Classification",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                reasoningLabel: "Provide your reasoning (optional):",
                reasoningPlaceholder: "Explain why you chose this answer...",
                submitBtn: "Submit Answer"
            },
            ro: {
                title: "Clasificarea Tipurilor de AI",
                language: "Limbă:",
                generateBtn: "Generează o nouă întrebare",
                backBtn: "Înapoi la Home",
                reasoningLabel: "Explică raționamentul (opțional):",
                reasoningPlaceholder: "Explică de ce ai ales acest răspuns...",
                submitBtn: "Trimite răspuns"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="ai-types-lang-select">${t.language}</label>
                    <select id="ai-types-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="ai-types-generate-btn">${t.generateBtn}</button>
                    <button id="back-home-btn" style="background: #95a5a6; margin-left: 10px;">${t.backBtn}</button>
                </div>

                <div id="ai-types-test-area" class="hidden">
                    <div id="ai-types-question-container">
                        <h3 id="ai-types-scenario-text"></h3>
                        <button id="ai-types-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                    </div>

                    <div id="ai-types-choices-container"></div>

                    <div id="ai-types-explanation-container">
                        <label for="ai-types-explanation-input">${t.reasoningLabel}</label>
                        <textarea id="ai-types-explanation-input" rows="3" placeholder="${t.reasoningPlaceholder}"></textarea>
                    </div>

                    <button id="ai-types-submit-btn">${t.submitBtn}</button>
                </div>

                <div id="ai-types-result-container" class="hidden">
                    <h3>Evaluation Result</h3>
                    <div id="ai-types-score-display"></div>
                    <div id="ai-types-feedback-summary"></div>
                    <button id="ai-types-toggle-golden-btn" class="hidden">Show/Hide Correct Explanation</button>
                    <div id="ai-types-golden-explanation" class="hidden"></div>
                    <button id="ai-types-download-evaluation-pdf" style="background: #16a085; color: white; margin-top: 15px;">📊 Download Evaluation as PDF</button>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const generateBtn = document.getElementById('ai-types-generate-btn');
        const submitBtn = document.getElementById('ai-types-submit-btn');
        const toggleGoldenBtn = document.getElementById('ai-types-toggle-golden-btn');
        const backBtn = document.getElementById('back-home-btn');
        const langSelect = document.getElementById('ai-types-lang-select');
        const downloadQuestionBtn = document.getElementById('ai-types-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('ai-types-download-evaluation-pdf');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }

        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitAnswer());
        }

        if (toggleGoldenBtn) {
            toggleGoldenBtn.addEventListener('click', () => {
                const goldenExplanation = document.getElementById('ai-types-golden-explanation');
                goldenExplanation.classList.toggle('hidden');
            });
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }

        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(
                        this.currentQuestionData,
                        this.currentUserAnswer,
                        this.currentEvaluation,
                        lang
                    );
                }
            });
        }
    },

    async generateQuestion() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const url = `${this.API_BASE_URL}/questions/generate/ai-types?lang=${lang}`;

        try {
            const response = await fetch(url);
            const data = await response.json();

            if (data.error) {
                alert('Error: ' + data.error);
                return;
            }

            this.currentQuestionKey = data.question_key;
            this.currentQuestionData = data;
            this.displayQuestion(data);

        } catch (error) {
            console.error('Error fetching question:', error);
            alert('Failed to load question');
        }
    },

    displayQuestion(data) {
        const testArea = document.getElementById('ai-types-test-area');
        const scenarioText = document.getElementById('ai-types-scenario-text');
        const choicesContainer = document.getElementById('ai-types-choices-container');
        const resultContainer = document.getElementById('ai-types-result-container');

        testArea.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        scenarioText.innerHTML = this.escapeHtml(data.scenario);

        // Display MCQ options
        let html = '<div class="choices-group">';
        data.options.forEach((opt, idx) => {
            const optionId = `ai-types-option-${idx}`;
            html += `
                <div class="choice-item">
                    <input type="radio" id="${optionId}" name="ai-types-choice" value="${this.escapeHtml(opt.key)}">
                    <label for="${optionId}">${this.escapeHtml(opt.name)}</label>
                </div>
            `;
        });
        html += '</div>';
        choicesContainer.innerHTML = html;
    },

    async submitAnswer() {
        const selectedOption = document.querySelector('input[name="ai-types-choice"]:checked');
        if (!selectedOption) {
            alert('Please select an answer');
            return;
        }

        const userAnswerKey = selectedOption.value;
        const userExplanation = document.getElementById('ai-types-explanation-input').value.trim();
        const lang = localStorage.getItem('selectedLang') || 'en';

        const payload = {
            question_key: this.currentQuestionKey,
            user_answer_key: userAnswerKey,
            user_explanation: userExplanation,
            lang: lang
        };

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/solve/ai-types`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const result = await response.json();

            if (result.error) {
                alert('Error: ' + result.error);
                return;
            }

            this.currentUserAnswer = {
                selected_option: userAnswerKey,
                explanation: userExplanation
            };
            this.currentEvaluation = result;

            this.displayResults(result);

        } catch (error) {
            console.error('Error submitting answer:', error);
            alert('Failed to submit answer');
        }
    },

    displayResults(result) {
        const resultContainer = document.getElementById('ai-types-result-container');
        const scoreDisplay = document.getElementById('ai-types-score-display');
        const feedbackSummary = document.getElementById('ai-types-feedback-summary');
        const goldenExplanation = document.getElementById('ai-types-golden-explanation');
        const toggleGoldenBtn = document.getElementById('ai-types-toggle-golden-btn');

        resultContainer.classList.remove('hidden');

        // Score
        const score = result.score_percent || 0;
        const isCorrect = result.is_correct_choice;
        const scoreColor = isCorrect ? '#27ae60' : '#e74c3c';
        scoreDisplay.innerHTML = `<p style="color: ${scoreColor}; font-size: 1.5em; font-weight: bold;">Score: ${score}%</p>`;

        // Feedback
        feedbackSummary.innerHTML = `<p>${this.escapeHtml(result.feedback)}</p>`;

        // Golden explanation
        if (result.golden_explanation) {
            goldenExplanation.innerHTML = `<div style="background: #ecf0f1; padding: 15px; border-radius: 5px; margin-top: 15px;">
                <strong>Correct Answer:</strong> ${this.escapeHtml(result.correct_answer.name)}<br><br>
                <strong>Explanation:</strong> ${this.escapeHtml(result.golden_explanation)}
            </div>`;
            toggleGoldenBtn.classList.remove('hidden');
        }
    }
};

// Knowledge Representation Page Component
const KnowledgeRepresentationPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentQuestionKey: '',
    currentQuestionData: null,

    escapeHtml(text) {
        if (text === null || text === undefined) {
            return '';
        }
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "Knowledge Representation",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                reasoningLabel: "Provide your reasoning (optional):",
                reasoningPlaceholder: "Explain why you chose this answer...",
                submitBtn: "Submit Answer"
            },
            ro: {
                title: "Reprezentarea Cunoașterii",
                language: "Limbă:",
                generateBtn: "Generează o nouă întrebare",
                backBtn: "Înapoi la Home",
                reasoningLabel: "Explică raționamentul (opțional):",
                reasoningPlaceholder: "Explică de ce ai ales acest răspuns...",
                submitBtn: "Trimite răspuns"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="kr-lang-select">${t.language}</label>
                    <select id="kr-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="kr-generate-btn">${t.generateBtn}</button>
                    <button id="back-home-btn" style="background: #95a5a6; margin-left: 10px;">${t.backBtn}</button>
                </div>

                <div id="kr-test-area" class="hidden">
                    <div id="kr-question-container">
                        <h3 id="kr-question-text"></h3>
                        <button id="kr-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                    </div>

                    <div id="kr-choices-container"></div>

                    <div id="kr-explanation-container">
                        <label for="kr-explanation-input">${t.reasoningLabel}</label>
                        <textarea id="kr-explanation-input" rows="3" placeholder="${t.reasoningPlaceholder}"></textarea>
                    </div>

                    <button id="kr-submit-btn">${t.submitBtn}</button>
                </div>

                <div id="kr-result-container" class="hidden">
                    <h3>Evaluation Result</h3>
                    <div id="kr-score-display"></div>
                    <div id="kr-feedback-summary"></div>
                    <button id="kr-toggle-golden-btn" class="hidden">Show/Hide Correct Explanation</button>
                    <div id="kr-golden-explanation" class="hidden"></div>
                    <button id="kr-download-evaluation-pdf" style="background: #16a085; color: white; margin-top: 15px;">📊 Download Evaluation as PDF</button>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const generateBtn = document.getElementById('kr-generate-btn');
        const submitBtn = document.getElementById('kr-submit-btn');
        const toggleGoldenBtn = document.getElementById('kr-toggle-golden-btn');
        const backBtn = document.getElementById('back-home-btn');
        const langSelect = document.getElementById('kr-lang-select');
        const downloadQuestionBtn = document.getElementById('kr-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('kr-download-evaluation-pdf');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }

        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitAnswer());
        }

        if (toggleGoldenBtn) {
            toggleGoldenBtn.addEventListener('click', () => {
                const goldenExplanation = document.getElementById('kr-golden-explanation');
                goldenExplanation.classList.toggle('hidden');
            });
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }

        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(
                        this.currentQuestionData,
                        this.currentUserAnswer,
                        this.currentEvaluation,
                        lang
                    );
                }
            });
        }
    },

    async generateQuestion() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const url = `${this.API_BASE_URL}/questions/generate/knowledge-representation?lang=${lang}`;

        try {
            const response = await fetch(url);
            const data = await response.json();

            if (data.error) {
                alert('Error: ' + data.error);
                return;
            }

            this.currentQuestionKey = data.question_key;
            this.currentQuestionData = data;
            this.displayQuestion(data);

        } catch (error) {
            console.error('Error fetching question:', error);
            alert('Failed to load question');
        }
    },

    displayQuestion(data) {
        const testArea = document.getElementById('kr-test-area');
        const questionText = document.getElementById('kr-question-text');
        const choicesContainer = document.getElementById('kr-choices-container');
        const resultContainer = document.getElementById('kr-result-container');

        testArea.classList.remove('hidden');
        resultContainer.classList.add('hidden');

        questionText.innerHTML = this.escapeHtml(data.question);

        // Display MCQ options
        let html = '<div class="choices-group">';
        data.options.forEach((opt, idx) => {
            const optionId = `kr-option-${idx}`;
            html += `
                <div class="choice-item">
                    <input type="radio" id="${optionId}" name="kr-choice" value="${this.escapeHtml(opt.key)}">
                    <label for="${optionId}">${this.escapeHtml(opt.name)}</label>
                </div>
            `;
        });
        html += '</div>';
        choicesContainer.innerHTML = html;
    },

    async submitAnswer() {
        const selectedOption = document.querySelector('input[name="kr-choice"]:checked');
        if (!selectedOption) {
            alert('Please select an answer');
            return;
        }

        const userAnswerKey = selectedOption.value;
        const userExplanation = document.getElementById('kr-explanation-input').value.trim();
        const lang = localStorage.getItem('selectedLang') || 'en';

        const payload = {
            question_key: this.currentQuestionKey,
            user_answer_key: userAnswerKey,
            user_explanation: userExplanation,
            lang: lang
        };

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/solve/knowledge-representation`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            const result = await response.json();

            if (result.error) {
                alert('Error: ' + result.error);
                return;
            }

            this.currentUserAnswer = {
                selected_option: userAnswerKey,
                explanation: userExplanation
            };
            this.currentEvaluation = result;

            this.displayResults(result);

        } catch (error) {
            console.error('Error submitting answer:', error);
            alert('Failed to submit answer');
        }
    },

    displayResults(result) {
        const resultContainer = document.getElementById('kr-result-container');
        const scoreDisplay = document.getElementById('kr-score-display');
        const feedbackSummary = document.getElementById('kr-feedback-summary');
        const goldenExplanation = document.getElementById('kr-golden-explanation');
        const toggleGoldenBtn = document.getElementById('kr-toggle-golden-btn');

        resultContainer.classList.remove('hidden');

        // Score
        const score = result.score_percent || 0;
        const isCorrect = result.is_correct_choice;
        const scoreColor = isCorrect ? '#27ae60' : '#e74c3c';
        scoreDisplay.innerHTML = `<p style="color: ${scoreColor}; font-size: 1.5em; font-weight: bold;">Score: ${score}%</p>`;

        // Feedback
        feedbackSummary.innerHTML = `<p>${this.escapeHtml(result.feedback)}</p>`;

        // Golden explanation
        if (result.golden_explanation) {
            goldenExplanation.innerHTML = `<div style="background: #ecf0f1; padding: 15px; border-radius: 5px; margin-top: 15px;">
                <strong>Correct Answer:</strong> ${this.escapeHtml(result.correct_answer.name)}<br><br>
                <strong>Explanation:</strong> ${this.escapeHtml(result.golden_explanation)}
            </div>`;
            toggleGoldenBtn.classList.remove('hidden');
        }
    }
};

// Search Problems Page Component
const SearchProblemsPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentProblemKey: '',

    escapeHtml(text) {
        if (text === null || text === undefined) {
            return '';
        }
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "Search Problem Identification",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                reasoningLabel: "Provide your reasoning:",
                reasoningPlaceholder: "Explain why you chose this answer...",
                submitBtn: "Submit Answer"
            },
            ro: {
                title: "Identificarea Problemelor de Căutare",
                language: "Limbă:",
                generateBtn: "Generează o nouă întrebare",
                backBtn: "Înapoi la Home",
                reasoningLabel: "Explică raționamentul:",
                reasoningPlaceholder: "Explică de ce ai ales acest răspuns...",
                submitBtn: "Trimite răspuns"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="search-lang-select">${t.language}</label>
                    <select id="search-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="search-generate-btn">${t.generateBtn}</button>
                    <button id="back-home-btn" style="background: #95a5a6; margin-left: 10px;">${t.backBtn}</button>
                </div>

                <div id="search-test-area" class="hidden">
                    <div id="search-question-container">
                        <h2 id="search-question-text"></h2>
                        <button id="search-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                    </div>

                    <div id="search-choices-container"></div>

                    <div id="search-explanation-container">
                        <label for="search-explanation-input">${t.reasoningLabel}</label>
                        <textarea id="search-explanation-input" rows="5" placeholder="${t.reasoningPlaceholder}"></textarea>
                    </div>

                    <button id="search-submit-btn">${t.submitBtn}</button>
                </div>

                <div id="search-result-container" class="hidden">
                    <h3>Evaluation Result</h3>
                    <div id="search-score-display"></div>
                    <div id="search-feedback-summary"></div>
                    <div id="search-breakdown-container"></div>
                    <button id="search-toggle-golden-btn" class="hidden">Show/Hide Correct Explanation</button>
                    <div id="search-golden-explanation" class="hidden"></div>
                    <button id="search-download-evaluation-pdf" style="background: #16a085; color: white; margin-top: 15px;">📊 Download Evaluation as PDF</button>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const generateBtn = document.getElementById('search-generate-btn');
        const submitBtn = document.getElementById('search-submit-btn');
        const toggleGoldenBtn = document.getElementById('search-toggle-golden-btn');
        const backBtn = document.getElementById('back-home-btn');
        const langSelect = document.getElementById('search-lang-select');
        const downloadQuestionBtn = document.getElementById('search-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('search-download-evaluation-pdf');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }

        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitAnswer());
        }

        if (toggleGoldenBtn) {
            toggleGoldenBtn.addEventListener('click', () => {
                const goldenExplanation = document.getElementById('search-golden-explanation');
                goldenExplanation.classList.toggle('hidden');
            });
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }

        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(
                        this.currentQuestionData,
                        this.currentUserAnswer,
                        this.currentEvaluation,
                        lang
                    );
                }
            });
        }
    },

    async generateQuestion() {
        const langSelect = document.getElementById('search-lang-select');
        const lang = langSelect ? langSelect.value : 'en';

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/generate/search-problem-identification?lang=${lang}`);
            if (!response.ok) throw new Error('Failed to fetch question.');

            const data = await response.json();
            this.displayQuestion(data);
        } catch (error) {
            console.error('Generation Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error generating question. Please ensure the backend server is running.');
            }
        }
    },

    async submitAnswer() {
        const selectedChoice = document.querySelector('input[name="search-choice"]:checked');
        if (!selectedChoice) {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Please select an answer.');
            }
            return;
        }

        const explanationInput = document.getElementById('search-explanation-input');
        const langSelect = document.getElementById('search-lang-select');

        const payload = {
            problem_key: this.currentProblemKey,
            user_answer_key: selectedChoice.value,
            user_explanation: explanationInput ? explanationInput.value : '',
            lang: langSelect ? langSelect.value : 'en'
        };

        // Store user answer for PDF download
        this.currentUserAnswer = {
            answer: selectedChoice.value,
            explanation: explanationInput ? explanationInput.value : ''
        };

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/solve/search-problem-identification`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            if (!response.ok) throw new Error('Failed to submit answer.');

            const result = await response.json();
            this.displayResult(result);
        } catch (error) {
            console.error('Submission Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error submitting answer.');
            }
        }
    },

    displayQuestion(data) {
        this.currentProblemKey = data.problem_key;
        this.currentQuestionData = data; // Store for PDF download

        const questionTextElem = document.getElementById('search-question-text');
        const choicesContainer = document.getElementById('search-choices-container');
        const explanationInput = document.getElementById('search-explanation-input');
        const resultContainer = document.getElementById('search-result-container');
        const testArea = document.getElementById('search-test-area');

        if (questionTextElem) questionTextElem.textContent = data.question;

        if (choicesContainer) {
            choicesContainer.innerHTML = '';
            data.choices.forEach((choice, index) => {
                const choiceId = `search-choice-${index}`;
                const item = document.createElement('div');
                item.classList.add('choice-item');

                const input = document.createElement('input');
                input.type = 'radio';
                input.id = choiceId;
                input.name = 'search-choice';
                input.value = choice.key;

                const label = document.createElement('label');
                label.htmlFor = choiceId;
                label.textContent = choice.name;

                item.appendChild(input);
                item.appendChild(label);
                choicesContainer.appendChild(item);
            });
        }

        if (explanationInput) explanationInput.value = '';
        if (resultContainer) resultContainer.classList.add('hidden');
        if (testArea) testArea.classList.remove('hidden');
    },

    displayResult(result) {
        this.currentEvaluation = result; // Store for PDF download

        const scoreDisplay = document.getElementById('search-score-display');
        const feedbackSummary = document.getElementById('search-feedback-summary');
        const breakdownContainer = document.getElementById('search-breakdown-container');
        const goldenExplanation = document.getElementById('search-golden-explanation');
        const toggleGoldenBtn = document.getElementById('search-toggle-golden-btn');
        const testArea = document.getElementById('search-test-area');
        const resultContainer = document.getElementById('search-result-container');

        const score = result.score_percent;
        if (scoreDisplay) {
            scoreDisplay.textContent = `Score: ${score}%`;
            if (score >= 85) scoreDisplay.style.color = '#16a085';
            else if (score >= 60) scoreDisplay.style.color = '#f39c12';
            else scoreDisplay.style.color = '#c0392b';
        }

        if (feedbackSummary) {
            feedbackSummary.textContent = result.is_correct_choice
                ? '✓ Your choice was correct!'
                : '✗ Your choice was incorrect.';
        }

        if (breakdownContainer) {
            breakdownContainer.innerHTML = '<h4>Score Breakdown:</h4>';
            const ul = document.createElement('ul');
            for (const [key, value] of Object.entries(result.score_breakdown)) {
                const li = document.createElement('li');
                li.textContent = `${key.replace(/_/g, ' ')}: ${value}`;
                ul.appendChild(li);
            }
            breakdownContainer.appendChild(ul);
        }

        if (goldenExplanation) {
            goldenExplanation.textContent = `Correct Explanation: ${result.golden_explanation}`;
            goldenExplanation.classList.add('hidden');
        }
        if (toggleGoldenBtn) toggleGoldenBtn.classList.remove('hidden');

        if (testArea) testArea.classList.add('hidden');
        if (resultContainer) resultContainer.classList.remove('hidden');
    }
};

// Nash Equilibrium Page Component
const NashEquilibriumPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentProblemKey: '',
    currentGameData: null,

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        // Translation strings
        const translations = {
            en: {
                title: "Nash Equilibrium (Pure Strategy)",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                justifyLabel: "Justify your answer",
                justifyPlaceholder: "Explain your choice...",
                submitBtn: "Submit Answer",
                revealBtn: "Reveal Correct Answer"
            },
            ro: {
                title: "Echilibru Nash (Strategie Pură)",
                language: "Limbă:",
                generateBtn: "Generează o nouă întrebare",
                backBtn: "Înapoi la Home",
                justifyLabel: "Justifică răspunsul",
                justifyPlaceholder: "Explică alegerea...",
                submitBtn: "Trimite răspuns",
                revealBtn: "Afișează răspuns corect"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="nash-lang-select">${t.language}</label>
                    <select id="nash-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="nash-generate-btn">${t.generateBtn}</button>
                    <button id="nash-back-home-btn" style="background: #95a5a6; margin-left: 10px;">${t.backBtn}</button>
                </div>

                <div id="nash-test-area" class="hidden">
                    <div id="nash-question-container">
                        <h2 id="nash-question-text"></h2>
                        <pre id="nash-matrix-view" class="mono" style="background:#1a1a1a; color:#e8e8e8; padding:12px; border:1px solid #444; border-radius:6px; white-space:pre-wrap;"></pre>
                        <button id="nash-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                    </div>

                    <div id="nash-choices" style="margin-top:12px;"></div>
                    
                    <div id="nash-explanation-container" style="margin-top:12px;">
                        <label for="nash-explanation-input">${t.justifyLabel}</label>
                        <textarea id="nash-explanation-input" rows="3" placeholder="${t.justifyPlaceholder}"></textarea>
                    </div>

                    <div class="row" style="margin-top:12px;">
                        <button id="nash-submit-btn">${t.submitBtn}</button>
                        <button id="nash-reveal-btn" class="secondary" style="margin-left:10px;">${t.revealBtn}</button>
                    </div>

                    <div id="nash-result" class="result"></div>
                    <button id="nash-download-evaluation-pdf" class="hidden" style="background: #16a085; color: white; margin-top: 15px;">📊 Download Evaluation as PDF</button>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const generateBtn = document.getElementById('nash-generate-btn');
        const submitBtn = document.getElementById('nash-submit-btn');
        const revealBtn = document.getElementById('nash-reveal-btn');
        const backBtn = document.getElementById('nash-back-home-btn');
        const langSelect = document.getElementById('nash-lang-select');
        const downloadQuestionBtn = document.getElementById('nash-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('nash-download-evaluation-pdf');

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }
        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitAnswer());
        }
        if (revealBtn) {
            revealBtn.addEventListener('click', () => this.revealCorrect());
        }
        if (backBtn) {
            backBtn.addEventListener('click', () => window.location.hash = '#/');
        }
        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }
        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }
        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(this.currentQuestionData, this.currentUserAnswer, this.currentEvaluation, lang);
                }
            });
        }
    },

    async generateQuestion() {
        const langSelect = document.getElementById('nash-lang-select');
        const lang = langSelect ? langSelect.value : 'en';

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/generate/nash-equilibrium?lang=${lang}`);
            if (!response.ok) throw new Error(`Failed: ${response.status}`);

            const data = await response.json();
            this.displayQuestion(data);
        } catch (error) {
            console.error('Nash Generation Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error generating Nash equilibrium question.');
            }
        }
    },

    displayQuestion(data) {
        this.currentProblemKey = data.problem_key;
        this.currentQuestionData = data;
        this.currentGameData = {
            matrix: data.matrix_json,
            rows: data.rows,
            cols: data.cols,
            expected_eq: data.expected_equilibrium
        };

        const questionElem = document.getElementById('nash-question-text');
        const matrixElem = document.getElementById('nash-matrix-view');
        const choicesElem = document.getElementById('nash-choices');
        const testArea = document.getElementById('nash-test-area');
        const expl = document.getElementById('nash-explanation-input');
        const result = document.getElementById('nash-result');

        if (questionElem) questionElem.textContent = data.question;
        if (matrixElem) matrixElem.textContent = data.matrix_text;

        // Render choices
        if (choicesElem) {
            choicesElem.innerHTML = '';
            data.choices.forEach((choice, idx) => {
                const id = `nash-choice-${idx}`;
                const div = document.createElement('div');
                div.className = 'choice-item';
                div.innerHTML = `<input type="radio" id="${id}" name="nash-choice" value="${choice.key}"> <label for="${id}">${choice.name}</label>`;
                choicesElem.appendChild(div);
            });
        }

        if (expl) expl.value = '';
        if (result) result.innerHTML = '';
        if (testArea) testArea.classList.remove('hidden');
    },

    submitAnswer() {
        const selected = document.querySelector('input[name="nash-choice"]:checked');
        const lang = localStorage.getItem('selectedLang') || 'en';

        if (!selected) {
            if (typeof NotificationSystem !== 'undefined') {
                const msg = lang === 'ro' ? 'Selectează o opțiune.' : 'Select an option.';
                NotificationSystem.warning(msg);
            }
            return;
        }

        const expl = document.getElementById('nash-explanation-input').value;
        const resultBox = document.getElementById('nash-result');
        const downloadEvaluationBtn = document.getElementById('nash-download-evaluation-pdf');

        this.currentUserAnswer = {
            answer: selected.value,
            explanation: expl
        };

        const payload = {
            game_matrix: this.currentGameData.matrix,
            rows: this.currentGameData.rows,
            cols: this.currentGameData.cols,
            user_answer_key: selected.value,
            user_explanation: expl,
            problem_key: this.currentProblemKey,
            lang: lang
        };

        fetch(`${this.API_BASE_URL}/game-theory/nash-eval`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload)
        })
            .then(r => r.json())
            .then(data => {
                this.currentEvaluation = data;
                if (downloadEvaluationBtn) downloadEvaluationBtn.classList.remove('hidden');
                if (resultBox) {
                    const statusText = data.is_correct ?
                        (lang === 'ro' ? '✓ Corect!' : '✓ Correct!') :
                        (lang === 'ro' ? '✗ Greșit!' : '✗ Wrong!');
                    const scoreLabel = lang === 'ro' ? 'Scor' : 'Score';
                    const answerLabel = lang === 'ro' ? 'Răspuns corect' : 'Correct answer';
                    const explanationLabel = lang === 'ro' ? 'Explicație corectă' : 'Correct Explanation';

                    const score = data.score_percent || 0;
                    resultBox.innerHTML = `${statusText}<br>${scoreLabel}: ${score}%<br>${answerLabel}: ${data.correct_answer}`;

                    if (data.golden_explanation) {
                        resultBox.innerHTML += `<br><br><strong>${explanationLabel}:</strong> ${data.golden_explanation}`;
                    }
                }
            })
            .catch(err => {
                console.error('Submit error:', err);
                const errMsg = lang === 'ro' ? 'Eroare' : 'Error';
                if (resultBox) resultBox.innerHTML = `${errMsg}: ${err}`;
            });
    },

    revealCorrect() {
        const resultBox = document.getElementById('nash-result');
        const lang = localStorage.getItem('selectedLang') || 'en';

        if (this.currentGameData.expected_eq.length > 0) {
            const eqs = this.currentGameData.expected_eq.map(e => `(${e.row_name},${e.col_name})`).join(', ');
            if (lang === 'ro') {
                resultBox.innerHTML = `Echilibrul(urile) Nash pur: ${eqs}`;
            } else {
                resultBox.innerHTML = `Pure strategy Nash equilibrium/equilibria: ${eqs}`;
            }
        } else {
            if (lang === 'ro') {
                resultBox.innerHTML = `Nu există echilibru Nash pur.`;
            } else {
                resultBox.innerHTML = `There is no pure strategy Nash equilibrium.`;
            }
        }
    }
};

// Game Theory Page Component
const GameTheoryPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentProblemKey: '',
    currentExpected: null,
    currentMode: 'minimax',
    currentChoices: [],

    escapeHtml(text) {
        if (text === null || text === undefined) {
            return '';
        }
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "Game Theory (Minimax / Alpha-Beta)",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                variedNote: "Varied question: choose answer (no automatic numeric evaluation).",
                justifyAnswer: "Justify answer",
                justifyPlaceholder: "Explain your choice",
                submitAnswer: "Submit answer",
                rootLabel: "Root value (your answer)",
                rootPlaceholder: "e.g. 3",
                leavesLabel: "Visited leaves (your answer)",
                leavesPlaceholder: "e.g. 4",
                checkBtn: "Check Answer",
                revealBtn: "Reveal Correct",
                evaluateTitle: "Evaluate Custom Tree",
                treeLabel: "Tree (text format)",
                evaluateBtn: "Evaluate Tree"
            },
            ro: {
                title: "Teoria Jocurilor (Minimax / Alpha-Beta)",
                language: "Limbă:",
                generateBtn: "Generează o nouă întrebare",
                backBtn: "Înapoi la Home",
                variedNote: "Întrebare variată: alege răspunsul (nu există evaluare numerică automată).",
                justifyAnswer: "Justifică răspunsul",
                justifyPlaceholder: "Explică alegerea",
                submitAnswer: "Trimite răspuns",
                rootLabel: "Valoare rădăcină (răspunsul tău)",
                rootPlaceholder: "ex. 3",
                leavesLabel: "Frunze vizitate (răspunsul tău)",
                leavesPlaceholder: "ex. 4",
                checkBtn: "Verifică răspuns",
                revealBtn: "Arată corect",
                evaluateTitle: "Evaluează arbore personalizat",
                treeLabel: "Arbore (format text)",
                evaluateBtn: "Evaluează arbore"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="gt-lang-select">${t.language}</label>
                    <select id="gt-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="gt-generate-btn">${t.generateBtn}</button>
                    <button id="gt-back-home-btn" style="background: #95a5a6; margin-left: 10px;">${t.backBtn}</button>
                </div>

                <div id="gt-test-area" class="hidden">
                    <div id="gt-question-container">
                        <h2 id="gt-question-text"></h2>
                        <pre id="gt-tree-view" class="mono" style="background:#1a1a1a; color:#e8e8e8; padding:12px; border:1px solid #444; border-radius:6px; white-space:pre-wrap;"></pre>
                        <button id="gt-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                        <div id="gt-varied-extra" class="mono" style="background:#f8f9fa; padding:12px; border:1px solid #ddd; border-radius:6px; white-space:pre-wrap; display:none;"></div>
                        <div id="gt-varied-choices" style="display:none; margin-top:12px;"></div>
                        <div id="gt-varied-note" class="note" style="display:none; margin-top:8px; color:#555;">${t.variedNote}</div>
                        <div id="gt-varied-reason" style="display:none; margin-top:12px;">
                            <label for="gt-varied-expl">${t.justifyAnswer}</label>
                            <textarea id="gt-varied-expl" rows="3" placeholder="${t.justifyPlaceholder}"></textarea>
                            <div class="row" style="margin-top:8px;">
                                <button id="gt-varied-submit" class="secondary">${t.submitAnswer}</button>
                            </div>
                            <div id="gt-varied-result" class="result"></div>
                        </div>
                    </div>

                    <div class="row two-cols" id="gt-answer-inputs">
                        <div>
                            <label for="gt-root-value">${t.rootLabel}</label>
                            <input id="gt-root-value" type="number" placeholder="${t.rootPlaceholder}" />
                        </div>
                        <div>
                            <label for="gt-visited-leaves">${t.leavesLabel}</label>
                            <input id="gt-visited-leaves" type="number" placeholder="${t.leavesPlaceholder}" />
                        </div>
                    </div>

                    <div class="row" id="gt-answer-actions">
                        <button id="gt-check-btn">${t.checkBtn}</button>
                        <button id="gt-reveal-btn" style="background:#8e44ad; margin-left:10px;">${t.revealBtn}</button>
                    </div>

                    <div id="gt-eval-block">
                        <h3 style="margin-top:24px;">${t.evaluateTitle}</h3>
                        <label for="gt-tree-text">${t.treeLabel}</label>
                        <textarea id="gt-tree-text" rows="6" placeholder="A: MAX children=B,C\nB: MIN children=D,E\nC: MIN children=F,G\nD: LEAF value=3\nE: LEAF value=5\nF: LEAF value=2\nG: LEAF value=9"></textarea>
                        <div class="row">
                            <button id="gt-eval-btn" class="secondary">${t.evaluateBtn}</button>
                        </div>
                        <div id="gt-eval-result" class="result"></div>
                        <div id="gt-trace" class="trace"></div>
                    </div>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const generateBtn = document.getElementById('gt-generate-btn');
        const checkBtn = document.getElementById('gt-check-btn');
        const revealBtn = document.getElementById('gt-reveal-btn');
        const evalBtn = document.getElementById('gt-eval-btn');
        const variedSubmit = document.getElementById('gt-varied-submit');
        const backBtn = document.getElementById('gt-back-home-btn');
        const langSelect = document.getElementById('gt-lang-select');
        const downloadQuestionBtn = document.getElementById('gt-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('gt-download-evaluation-pdf');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                const newLang = e.target.value;
                localStorage.setItem('selectedLang', newLang);
                console.log('GameTheory language changed to:', newLang);
                this.render();
                this.attachEventListeners();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }

        if (checkBtn) {
            checkBtn.addEventListener('click', () => this.checkAnswer());
        }
        if (revealBtn) {
            revealBtn.addEventListener('click', () => this.revealCorrect());
        }
        if (evalBtn) {
            evalBtn.addEventListener('click', () => this.evaluateCustomTree());
        }

        if (variedSubmit) {
            variedSubmit.addEventListener('click', () => this.submitVariedAnswer());
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }

        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(this.currentQuestionData, this.currentUserAnswer, this.currentEvaluation, lang);
                }
            });
        }
    },

    async generateQuestion() {
        const langSelect = document.getElementById('gt-lang-select');
        const lang = langSelect ? langSelect.value : 'en';

        // 50/50: varied GT vs minimax tree
        const useVaried = Math.random() < 0.5;

        try {
            const url = useVaried
                ? `${this.API_BASE_URL}/questions/generate/varied-game-theory?lang=${lang}`
                : `${this.API_BASE_URL}/questions/generate/minimax-alpha-beta?lang=${lang}`;

            const response = await fetch(url);
            if (!response.ok) throw new Error(`Failed: ${response.status}`);

            const data = await response.json();
            if (!useVaried && data.tree) {
                this.displayGeneratedQuestion(data);
            } else {
                this.displayVariedQuestion(data);
            }
        } catch (error) {
            console.error('GT Generation Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error generating game theory question. Check console.');
            }
        }
    },
    displayVariedQuestion(data) {
        this.currentMode = 'varied';
        this.currentExpected = null;
        this.currentProblemKey = data.problem_key || data.key || '';
        this.currentQuestionData = data;
        this.currentChoices = Array.isArray(data.choices) ? data.choices : [];
        const questionTextElem = document.getElementById('gt-question-text');
        const treeViewElem = document.getElementById('gt-tree-view');
        const extra = document.getElementById('gt-varied-extra');
        const choicesBox = document.getElementById('gt-varied-choices');
        const note = document.getElementById('gt-varied-note');
        const reasonBox = document.getElementById('gt-varied-reason');
        const resultBox = document.getElementById('gt-varied-result');
        const testArea = document.getElementById('gt-test-area');
        const answerInputs = document.getElementById('gt-answer-inputs');
        const answerActions = document.getElementById('gt-answer-actions');
        const rootInput = document.getElementById('gt-root-value');
        const leavesInput = document.getElementById('gt-visited-leaves');
        const treeText = document.getElementById('gt-tree-text');
        const evalBlock = document.getElementById('gt-eval-block');

        if (questionTextElem) questionTextElem.textContent = data.question || 'Întrebare variată Game Theory';
        if (treeViewElem) treeViewElem.textContent = '';
        if (extra) {
            extra.style.display = 'none';
            extra.textContent = '';
        }
        if (choicesBox) {
            choicesBox.style.display = 'block';
            choicesBox.innerHTML = '';
            if (Array.isArray(data.choices)) {
                data.choices.forEach((choice, idx) => {
                    const id = `gt-var-choice-${idx}`;
                    const div = document.createElement('div');
                    div.className = 'choice-item';
                    div.innerHTML = `<input type="radio" id="${id}" name="gt-var-choice" value="${choice.key}"> <label for="${id}">${choice.name}</label>`;
                    choicesBox.appendChild(div);
                });
            }
        }
        if (note) note.style.display = 'block';
        if (reasonBox) reasonBox.style.display = 'block';
        if (resultBox) resultBox.innerHTML = '';
        if (answerInputs) answerInputs.style.display = 'none';
        if (answerActions) answerActions.style.display = 'none';
        if (rootInput) rootInput.value = '';
        if (leavesInput) leavesInput.value = '';
        if (treeText) treeText.value = '';
        if (evalBlock) evalBlock.style.display = 'none';
        if (testArea) testArea.classList.remove('hidden');
    },
    displayGeneratedQuestion(data) {
        this.currentMode = 'minimax';
        this.currentProblemKey = data.problem_key || '';
        this.currentQuestionData = data;
        this.currentExpected = {
            root_value: data.expected_root_value,
            visited_leaves: data.expected_visited_leaves,
            tree_text: data.tree
        };

        const questionTextElem = document.getElementById('gt-question-text');
        const treeViewElem = document.getElementById('gt-tree-view');
        const extra = document.getElementById('gt-varied-extra');
        const choicesBox = document.getElementById('gt-varied-choices');
        const note = document.getElementById('gt-varied-note');
        const reasonBox = document.getElementById('gt-varied-reason');
        const resultBox = document.getElementById('gt-varied-result');
        const testArea = document.getElementById('gt-test-area');
        const answerInputs = document.getElementById('gt-answer-inputs');
        const answerActions = document.getElementById('gt-answer-actions');
        const rootInput = document.getElementById('gt-root-value');
        const leavesInput = document.getElementById('gt-visited-leaves');
        const treeText = document.getElementById('gt-tree-text');
        const evalBlock = document.getElementById('gt-eval-block');

        if (questionTextElem) questionTextElem.textContent = data.question;
        if (treeViewElem) treeViewElem.textContent = data.tree;
        if (extra) {
            extra.style.display = 'none';
            extra.textContent = '';
        }
        if (choicesBox) {
            choicesBox.style.display = 'none';
            choicesBox.innerHTML = '';
        }
        if (note) note.style.display = 'none';
        if (reasonBox) reasonBox.style.display = 'none';
        if (resultBox) resultBox.innerHTML = '';
        if (answerInputs) answerInputs.style.display = 'flex';
        if (answerActions) answerActions.style.display = 'flex';
        if (rootInput) rootInput.value = '';
        if (leavesInput) leavesInput.value = '';
        if (treeText) treeText.value = data.tree;
        if (evalBlock) evalBlock.style.display = 'block';
        if (testArea) testArea.classList.remove('hidden');
    },

    checkAnswer() {
        if (this.currentMode !== 'minimax') {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Această întrebare este variată, fără răspuns numeric (Minimax). Generează din nou pentru un arbore Minimax.');
            }
            return;
        }
        const rootInput = document.getElementById('gt-root-value');
        const leavesInput = document.getElementById('gt-visited-leaves');
        const resultBox = document.getElementById('gt-eval-result');
        const downloadEvaluationBtn = document.getElementById('gt-download-evaluation-pdf');

        const rootAns = Number(rootInput?.value || '');
        const leavesAns = Number(leavesInput?.value || '');

        if (Number.isNaN(rootAns) || Number.isNaN(leavesAns)) {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Please fill both numeric answers.');
            }
            return;
        }

        this.currentUserAnswer = {
            answer: `Root: ${rootAns}, Leaves: ${leavesAns}`,
            root_value: rootAns,
            visited_leaves: leavesAns
        };

        const okRoot = rootAns === this.currentExpected?.root_value;
        const okLeaves = leavesAns === this.currentExpected?.visited_leaves;

        this.currentEvaluation = {
            is_correct: okRoot && okLeaves,
            score_percent: (okRoot && okLeaves) ? 100 : 0,
            correct_answer: `Root: ${this.currentExpected?.root_value}, Leaves: ${this.currentExpected?.visited_leaves}`
        };

        if (downloadEvaluationBtn) downloadEvaluationBtn.classList.remove('hidden');

        resultBox.innerHTML = `
            <div>
                Root value: ${okRoot ? '✓ Correct' : '✗ Incorrect'} (expected ${this.currentExpected?.root_value})
            </div>
            <div>
                Visited leaves: ${okLeaves ? '✓ Correct' : '✗ Incorrect'} (expected ${this.currentExpected?.visited_leaves})
            </div>
        `;
    },

    revealCorrect() {
        if (this.currentMode !== 'minimax') {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Întrebarea curentă este variată, nu are valori numerice.');
            }
            return;
        }
        const resultBox = document.getElementById('gt-eval-result');
        resultBox.innerHTML = `Correct root value: ${this.currentExpected?.root_value}; visited leaves: ${this.currentExpected?.visited_leaves}`;
    },

    async submitVariedAnswer() {
        if (this.currentMode !== 'varied') {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Nu e o întrebare variată acum.');
            }
            return;
        }
        const selected = document.querySelector('input[name="gt-var-choice"]:checked');
        const expl = document.getElementById('gt-varied-expl');
        const resultBox = document.getElementById('gt-varied-result');
        const langSelect = document.getElementById('gt-lang-select');
        if (!selected) {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Selectează o opțiune.');
            }
            return;
        }
        const payload = {
            problem_key: this.currentProblemKey,
            user_answer_key: selected.value,
            user_explanation: expl ? expl.value : '',
            lang: langSelect ? langSelect.value : 'en'
        };
        try {
            const res = await fetch(`${this.API_BASE_URL}/questions/solve/game-theory`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            if (!res.ok) throw new Error(data.error || 'Submit failed');
            if (resultBox) {
                resultBox.innerHTML = `Scor: ${data.score_percent}% | Răspuns corect: ${data.correct_answer?.name || data.correct_answer?.key || '?'}`;
            }
        } catch (err) {
            console.error('Varied submit error:', err);
            if (resultBox) resultBox.innerHTML = `Eroare: ${err}`;
        }
    },

    async evaluateCustomTree() {
        const traceBox = document.getElementById('gt-trace');
        const resultBox = document.getElementById('gt-eval-result');
        const treeText = document.getElementById('gt-tree-text').value;

        traceBox.innerHTML = '';
        resultBox.innerHTML = '';

        if (!treeText || !treeText.trim()) {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Please paste a tree in the text area.');
            }
            return;
        }

        try {
            const response = await fetch(`${this.API_BASE_URL}/game-theory/minimax-eval`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ tree: treeText })
            });
            if (!response.ok) throw new Error('Evaluation failed');

            const data = await response.json();
            resultBox.innerHTML = `Root: ${data.root} | Value: ${data.root_value} | Visited leaves: ${data.visited_leaves}`;
            if (Array.isArray(data.trace)) {
                const formatStep = (s) => {
                    const node = s.node ?? '?';
                    const type = s.type ?? '?';
                    const alpha = s.alpha ?? '?';
                    const beta = s.beta ?? '?';
                    const chosen = s.chosen ?? '?';
                    return `<div class="trace-step"><code>${node}</code> [${type}] α=${alpha}, β=${beta} → chosen=${chosen}</div>`;
                };
                traceBox.innerHTML = '<h4>Trace</h4>' + data.trace.map(formatStep).join('');
            }
        } catch (err) {
            console.error('Evaluate Error:', err);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error evaluating the tree.');
            }
        }
    }
};

// ============ GENERATE TEST PAGE COMPONENT ============

const GenerateTestPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentTest: null,
    userAnswers: {},
    availableChapters: null,

    notify(message, type = 'info') {
        if (typeof NotificationSystem !== 'undefined') {
            const fn = NotificationSystem[type] || NotificationSystem.show;
            fn.call(NotificationSystem, message);
        } else {
            // Fallback to console + alert to avoid silent failures if notifications aren't loaded
            console[type === 'error' ? 'error' : 'log'](message);
            if (typeof alert !== 'undefined') alert(message);
        }
    },

    init() {
        this.render();
        this.attachEventListeners();
        this.loadAvailableChapters();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "Generate Complete Test",
                subtitle: "Create a comprehensive test with questions from all topics",
                quickTestTitle: "Quick Test (4 Questions)",
                quickTestDesc: "Generate a test with one question from each main topic",
                customTestTitle: "Custom Test (Select Chapters)",
                customTestDesc: "Select specific chapters and number of questions",
                language: "Language:",
                generateBtn: "Generate Quick Test",
                generateCustomBtn: "Generate Custom Test",
                backBtn: "Back to Home",
                submitBtn: "Submit & View Results",
                downloadBtn: "Download PDF",
                regenerateBtn: "Regenerate Test",
                loading: "Generating test...",
                testTitle: "AI Knowledge Test",
                score: "Your Score",
                selectChapters: "Select Chapters:",
                numQuestions: "Number of Questions:",
                selectAll: "Select All",
                deselectAll: "Deselect All",
                noChaptersSelected: "Please select at least one chapter",
                chapterAvailable: "Available",
                chapterUnavailable: "Coming soon"
            },
            ro: {
                title: "Generează Test Complet",
                subtitle: "Creează un test cuprinzător cu întrebări din toate subiectele",
                quickTestTitle: "Test Rapid (4 Întrebări)",
                quickTestDesc: "Generează un test cu câte o întrebare din fiecare subiect principal",
                customTestTitle: "Test Personalizat (Selectare Capitole)",
                customTestDesc: "Selectează capitole specifice și numărul de întrebări",
                language: "Limbă:",
                generateBtn: "Generează Test Rapid",
                generateCustomBtn: "Generează Test Personalizat",
                backBtn: "Înapoi la Home",
                submitBtn: "Trimite & Vezi Rezultate",
                downloadBtn: "Descarcă PDF",
                regenerateBtn: "Regenerează Test",
                loading: "Se generează testul...",
                testTitle: "Test Cunoștințe AI",
                score: "Scorul Tău",
                selectChapters: "Selectează Capitole:",
                numQuestions: "Număr Întrebări:",
                selectAll: "Selectează Tot",
                deselectAll: "Deselectează Tot",
                noChaptersSelected: "Te rog selectează cel puțin un capitol",
                chapterAvailable: "Disponibil",
                chapterUnavailable: "În curând"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <p style="font-size: 16px; color: var(--text-secondary); margin: 20px 0;">${t.subtitle}</p>
                
                <div class="controls" style="margin-bottom: 30px;">
                    <label for="test-lang-select">${t.language}</label>
                    <select id="test-lang-select" style="padding: 8px; font-size: 16px; margin-right: 15px;">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="back-home-test-btn" class="btn btn-secondary">${t.backBtn}</button>
                </div>

                <!-- Quick Test Section -->
                <div style="background: #f8f9fa; padding: 25px; border-radius: 10px; margin-bottom: 25px; border-left: 5px solid #3498db;">
                    <h3 style="margin: 0 0 10px 0; color: #3498db;">
                        <i class="fas fa-bolt"></i> ${t.quickTestTitle}
                    </h3>
                    <p style="color: #666; margin: 0 0 15px 0;">${t.quickTestDesc}</p>
                    <button id="generate-test-btn" class="btn btn-primary" style="font-size: 16px;">
                        <i class="fas fa-play"></i> ${t.generateBtn}
                    </button>
                </div>

                <!-- Custom Test Section -->
                <div style="background: #f8f9fa; padding: 25px; border-radius: 10px; border-left: 5px solid #9b59b6;">
                    <h3 style="margin: 0 0 10px 0; color: #9b59b6;">
                        <i class="fas fa-sliders-h"></i> ${t.customTestTitle}
                    </h3>
                    <p style="color: #666; margin: 0 0 20px 0;">${t.customTestDesc}</p>
                    
                    <div style="margin-bottom: 20px;">
                        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                            <label style="font-weight: bold; font-size: 15px;">${t.selectChapters}</label>
                            <div>
                                <button id="select-all-chapters" class="btn btn-secondary" style="font-size: 13px; padding: 5px 12px; margin-right: 5px;">
                                    ${t.selectAll}
                                </button>
                                <button id="deselect-all-chapters" class="btn btn-secondary" style="font-size: 13px; padding: 5px 12px;">
                                    ${t.deselectAll}
                                </button>
                            </div>
                        </div>
                        <div id="chapters-list" style="display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 12px;">
                            <div style="text-align: center; color: #999; padding: 20px;">
                                <i class="fas fa-spinner fa-spin"></i> Loading chapters...
                            </div>
                        </div>
                    </div>

                    <div style="margin-bottom: 20px;">
                        <label for="num-questions-input" style="font-weight: bold; font-size: 15px; display: block; margin-bottom: 8px;">
                            ${t.numQuestions}
                        </label>
                        <input 
                            type="number" 
                            id="num-questions-input" 
                            min="1" 
                            max="50" 
                            value="10" 
                            style="padding: 10px; font-size: 16px; width: 150px; border: 2px solid #ddd; border-radius: 5px;"
                        />
                        <span style="margin-left: 10px; color: #666; font-size: 14px;">(1-50)</span>
                    </div>

                    <button id="generate-custom-test-btn" class="btn" style="background: #9b59b6; color: white; font-size: 16px;">
                        <i class="fas fa-cogs"></i> ${t.generateCustomBtn}
                    </button>
                </div>

                <div id="test-loading" class="hidden">
                    <div class="loading-state">
                        <div class="spinner"></div>
                        <p>${t.loading}</p>
                    </div>
                </div>

                <div id="test-container" class="hidden" style="margin-top: 40px;">
                    <h3 style="text-align: center; margin-bottom: 30px;">${t.testTitle}</h3>
                    <div id="test-questions"></div>
                    
                    <div style="margin-top: 40px; text-align: center; display: flex; gap: 15px; justify-content: center; flex-wrap: wrap;">
                        <button id="submit-test-btn" class="btn btn-success">${t.submitBtn}</button>
                        <button id="download-pdf-btn" class="btn btn-secondary">${t.downloadBtn}</button>
                        <button id="regenerate-test-btn" class="btn btn-primary">${t.regenerateBtn}</button>
                    </div>
                </div>

                <div id="test-results" class="hidden results-container">
                    <h3>${t.score}</h3>
                    <div id="test-score-display" class="score-display"></div>
                    <div id="test-feedback-details" style="margin-top: 30px;"></div>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const langSelect = document.getElementById('test-lang-select');
        const generateBtn = document.getElementById('generate-test-btn');
        const generateCustomBtn = document.getElementById('generate-custom-test-btn');
        const selectAllBtn = document.getElementById('select-all-chapters');
        const deselectAllBtn = document.getElementById('deselect-all-chapters');
        const backBtn = document.getElementById('back-home-test-btn');
        const submitBtn = document.getElementById('submit-test-btn');
        const downloadBtn = document.getElementById('download-pdf-btn');
        const regenerateBtn = document.getElementById('regenerate-test-btn');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
                this.loadAvailableChapters();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateTest());
        }

        if (generateCustomBtn) {
            generateCustomBtn.addEventListener('click', () => this.generateCustomTest());
        }

        if (selectAllBtn) {
            selectAllBtn.addEventListener('click', () => this.selectAllChapters(true));
        }

        if (deselectAllBtn) {
            deselectAllBtn.addEventListener('click', () => this.selectAllChapters(false));
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitTest());
        }

        if (downloadBtn) {
            downloadBtn.addEventListener('click', () => this.downloadPDF());
        }

        if (regenerateBtn) {
            regenerateBtn.addEventListener('click', () => this.generateTest());
        }
    },

    async loadAvailableChapters() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const chaptersList = document.getElementById('chapters-list');

        if (!chaptersList) return;

        try {
            const response = await fetch(`${this.API_BASE_URL}/test/chapters?lang=${lang}`);
            if (!response.ok) throw new Error('Failed to fetch chapters');

            const data = await response.json();
            this.availableChapters = data.chapters;

            chaptersList.innerHTML = this.availableChapters.map((chapter, index) => {
                const isAvailable = chapter.has_questions;
                const statusBadge = isAvailable
                    ? `<span style="background: #27ae60; color: white; padding: 3px 8px; border-radius: 12px; font-size: 11px; margin-left: 8px;">✓</span>`
                    : `<span style="background: #95a5a6; color: white; padding: 3px 8px; border-radius: 12px; font-size: 11px; margin-left: 8px;">⏳</span>`;

                return `
                    <label style="
                        display: flex; 
                        align-items: center; 
                        padding: 12px; 
                        background: white; 
                        border: 2px solid ${isAvailable ? '#ddd' : '#eee'}; 
                        border-radius: 8px;
                        cursor: ${isAvailable ? 'pointer' : 'not-allowed'};
                        opacity: ${isAvailable ? '1' : '0.6'};
                        transition: all 0.2s;
                    " ${isAvailable ? '' : 'title="' + (lang === 'ro' ? 'În curând' : 'Coming soon') + '"'}>
                        <input 
                            type="checkbox" 
                            class="chapter-checkbox" 
                            data-chapter="${chapter.key}"
                            ${isAvailable ? '' : 'disabled'}
                            style="margin-right: 10px; width: 18px; height: 18px; cursor: ${isAvailable ? 'pointer' : 'not-allowed'};"
                        />
                        <span style="flex: 1; font-size: 14px; color: #333; font-weight: 500;">${chapter.name}</span>
                        ${statusBadge}
                    </label>
                `;
            }).join('');

            // Add hover effect
            const labels = chaptersList.querySelectorAll('label');
            labels.forEach(label => {
                if (!label.querySelector('input:disabled')) {
                    label.addEventListener('mouseenter', () => {
                        label.style.borderColor = '#9b59b6';
                        label.style.background = '#f8f9fa';
                    });
                    label.addEventListener('mouseleave', () => {
                        label.style.borderColor = '#ddd';
                        label.style.background = 'white';
                    });
                }
            });

        } catch (error) {
            console.error('Error loading chapters:', error);
            chaptersList.innerHTML = `<p style="color: #e74c3c; text-align: center; padding: 20px;">
                ${lang === 'ro' ? 'Eroare la încărcarea capitolelor' : 'Error loading chapters'}
            </p>`;
        }
    },

    selectAllChapters(select) {
        const checkboxes = document.querySelectorAll('.chapter-checkbox:not(:disabled)');
        checkboxes.forEach(cb => cb.checked = select);
    },

    async generateCustomTest() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const loadingDiv = document.getElementById('test-loading');
        const testContainer = document.getElementById('test-container');
        const resultsDiv = document.getElementById('test-results');
        const numQuestionsInput = document.getElementById('num-questions-input');

        // Get selected chapters
        const selectedChapters = Array.from(document.querySelectorAll('.chapter-checkbox:checked'))
            .map(cb => cb.dataset.chapter);

        if (selectedChapters.length === 0) {
            const msg = lang === 'ro'
                ? 'Te rog selectează cel puțin un capitol!'
                : 'Please select at least one chapter!';
            this.notify(msg, 'warning');
            return;
        }

        const numQuestions = parseInt(numQuestionsInput.value) || 10;
        if (numQuestions < 1 || numQuestions > 50) {
            const msg = lang === 'ro'
                ? 'Numărul de întrebări trebuie să fie între 1 și 50!'
                : 'Number of questions must be between 1 and 50!';
            this.notify(msg, 'warning');
            return;
        }

        // Reset
        this.currentTest = null;
        this.userAnswers = {};
        if (resultsDiv) resultsDiv.classList.add('hidden');
        if (testContainer) testContainer.classList.add('hidden');
        if (loadingDiv) loadingDiv.classList.remove('hidden');

        try {
            console.log('Generating custom test:', { selectedChapters, numQuestions, lang });

            const response = await fetch(`${this.API_BASE_URL}/test/generate`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    chapters: selectedChapters,
                    num_questions: numQuestions,
                    lang: lang
                })
            });

            console.log('Response status:', response.status);
            console.log('Response ok:', response.ok);

            if (!response.ok) {
                const errorText = await response.text();
                console.error('Server error response:', errorText);
                throw new Error(`Server error: ${response.status}`);
            }

            const data = await response.json();
            console.log('Custom test generated - full response:', data);
            console.log('Questions array:', data.questions);

            // Check for error response from backend
            if (data.error) {
                const errorMsg = lang === 'ro' ? (data.message_ro || data.error) : (data.message_en || data.error);
                console.warn('Backend returned error:', errorMsg);
                this.notify(errorMsg, 'warning');
                if (loadingDiv) loadingDiv.classList.add('hidden');
                return;
            }

            if (!data.questions || !Array.isArray(data.questions)) {
                console.error('Invalid response format - missing questions array');
                throw new Error('Invalid response format from server');
            }

            if (data.questions.length === 0) {
                const msg = lang === 'ro'
                    ? 'Nu s-au putut genera întrebări din capitolele selectate. Încearcă alte capitole.'
                    : 'Could not generate questions from selected chapters. Try other chapters.';
                this.notify(msg, 'warning');
                if (loadingDiv) loadingDiv.classList.add('hidden');
                return;
            }

            this.currentTest = {
                questions: data.questions.map((q, index) => ({
                    ...q,
                    index: index
                })),
                isCustomTest: true
            };

            console.log('About to call displayTest with:', this.currentTest);
            this.displayTest();
            if (loadingDiv) loadingDiv.classList.add('hidden');
            if (testContainer) testContainer.classList.remove('hidden');

            const successMsg = lang === 'ro'
                ? `Test generat cu succes! ${data.questions.length} întrebări din capitolele selectate.`
                : `Test generated successfully! ${data.questions.length} questions from selected chapters.`;
            this.notify(successMsg, 'success');

        } catch (error) {
            console.error('Error generating custom test:', error);
            console.error('Error message:', error.message);
            console.error('Error stack:', error.stack);
            if (loadingDiv) loadingDiv.classList.add('hidden');
            const errorMsg = lang === 'ro'
                ? `Eroare la generarea testului: ${error.message}`
                : `Error generating test: ${error.message}`;
            this.notify(errorMsg, 'error');
        }
    },

    async generateTest() {
        console.log('🚀 Starting test generation...');
        const loadingDiv = document.getElementById('test-loading');
        const testContainer = document.getElementById('test-container');
        const resultsDiv = document.getElementById('test-results');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const fetchJson = async (url) => {
            console.log(`📡 Fetching: ${url}`);
            const res = await fetch(url);
            console.log(`📥 Response status for ${url}: ${res.status}`);
            if (!res.ok) {
                const errorText = await res.text();
                console.error(`❌ Failed to fetch ${url}: ${res.status} - ${errorText}`);
                throw new Error(`Request failed (${res.status}) for ${url}`);
            }
            const data = await res.json();
            console.log(`✅ Successfully fetched data from ${url}:`, data);
            return data;
        };

        // Reset
        this.currentTest = null;
        this.userAnswers = {};
        if (resultsDiv) resultsDiv.classList.add('hidden');
        if (testContainer) testContainer.classList.add('hidden');
        if (loadingDiv) loadingDiv.classList.remove('hidden');
        console.log('🔄 UI reset complete, loading spinner visible');

        try {
            console.log('📝 Generating questions from all topics...');
            // Generate questions from each topic
            const [searchQ, nashQ, gameQ, cspQ] = await Promise.all([
                fetchJson(`${this.API_BASE_URL}/questions/generate/search-problem-identification?lang=${lang}`),
                fetchJson(`${this.API_BASE_URL}/questions/generate/nash-equilibrium?lang=${lang}`),
                fetchJson(`${this.API_BASE_URL}/questions/generate/minimax-alpha-beta?lang=${lang}`),
                fetchJson(`${this.API_BASE_URL}/questions/generate/csp-backtracking?lang=${lang}`)
            ]);
            console.log('✅ All questions fetched successfully!');
            console.log('Search Q:', searchQ);
            console.log('Nash Q:', nashQ);
            console.log('Game Q:', gameQ);
            console.log('CSP Q:', cspQ);

            // Extract and save correct answers for display later
            // For search problems, find the correct choice
            if (searchQ.choices && Array.isArray(searchQ.choices)) {
                console.log('🔍 Processing search choices:', searchQ.choices);

                // Try multiple ways to find correct answer
                let correctChoice = searchQ.choices.find(c => c.is_correct === true);

                if (!correctChoice && searchQ.correct_answer) {
                    correctChoice = searchQ.choices.find(c => c.key === searchQ.correct_answer);
                }

                if (!correctChoice && searchQ.correct_answer_key) {
                    correctChoice = searchQ.choices.find(c => c.key === searchQ.correct_answer_key);
                }

                // If still not found, use first choice as fallback (it was added first before shuffle)
                // This is a temporary workaround - ideally backend should always provide is_correct
                if (!correctChoice && searchQ.choices.length > 0) {
                    console.warn('⚠️ Backend did not provide is_correct flag. Falling back to first choice (may be incorrect)');
                    // Don't assume first choice without proper flag
                    console.warn('Search Q full object:', searchQ);
                }

                if (correctChoice) {
                    searchQ.correct_answer_key = correctChoice.key;
                    searchQ.correct_answer_name = correctChoice.name;
                    console.log('✅ Saved correct answer:', correctChoice);
                } else {
                    console.error('❌ Could not find correct answer for search problem');
                }
            }

            this.currentTest = {
                questions: [
                    { ...searchQ, topic: 'search', index: 0 },
                    { ...nashQ, topic: 'nash', index: 1 },
                    { ...gameQ, topic: 'game', index: 2 },
                    { ...cspQ, topic: 'csp', index: 3 }
                ]
            };
            console.log('📦 Test object created:', this.currentTest);

            console.log('🎨 Displaying test...');
            this.displayTest();
            if (loadingDiv) loadingDiv.classList.add('hidden');
            if (testContainer) testContainer.classList.remove('hidden');
            console.log('✨ Test generation complete and displayed!');

        } catch (error) {
            console.error('❌ Error generating test:', error);
            console.error('Error stack:', error.stack);
            if (loadingDiv) loadingDiv.classList.add('hidden');
            this.notify('Error generating test. Please ensure the backend server is running on http://127.0.0.1:5000', 'error');
        }
    },

    displayTest() {
        console.log('🎨 displayTest() called');
        const questionsDiv = document.getElementById('test-questions');
        console.log('questionsDiv element:', questionsDiv);
        console.log('currentTest:', this.currentTest);
        if (!questionsDiv || !this.currentTest) {
            console.error('❌ Cannot display test - missing questionsDiv or currentTest');
            return;
        }

        const topicIcons = {
            search: '🔍',
            nash: '⚖️',
            game: '🎮',
            csp: '🧩'
        };

        const topicNames = {
            search: 'Search Problems',
            nash: 'Nash Equilibrium',
            game: 'Game Theory',
            csp: 'CSP Backtracking'
        };

        const totalQuestions = this.currentTest.questions.length;

        let html = '';
        this.currentTest.questions.forEach((q, idx) => {
            // Get topic info - either from q.topic or q.type
            const topicKey = q.topic || q.type || 'general';
            const topicIcon = topicIcons[topicKey] || '📝';
            const topicName = topicNames[topicKey] || q.chapter_name || (q.type ? q.type.toUpperCase() : 'Question');

            const questionText = q.question || q.question_text || q.scenario || q.problem_description || 'No question text available';
            html += `
                <div class="question-card" style="margin-bottom: 30px;">
                    <div class="question-header">
                        <span class="topic-badge">${topicIcon} ${this.escapeHtml(topicName)}</span>
                        <span style="font-size: 14px; color: var(--text-muted);">Question ${idx + 1}/${totalQuestions}</span>
                    </div>
                    <div class="question-content">
                        <p class="question-text">${this.escapeHtml(questionText)}</p>
                        ${this.renderQuestionInput(q, idx)}
                    </div>
                </div>
            `;
        });

        questionsDiv.innerHTML = html;

        // Attach event listeners for user inputs
        this.attachAnswerListeners();
    },

    attachAnswerListeners() {
        console.log('🔗 Attaching answer listeners...');

        // Listen to radio button changes
        const radios = document.querySelectorAll('input[type="radio"]');
        console.log(`Found ${radios.length} radio buttons`);
        radios.forEach(radio => {
            radio.addEventListener('change', (e) => {
                const questionIndex = parseInt(e.target.name.split('_')[1]);
                if (!this.userAnswers[questionIndex]) {
                    this.userAnswers[questionIndex] = {};
                }
                this.userAnswers[questionIndex].answer = e.target.value;
                console.log(`✓ Radio answer saved for question ${questionIndex}:`, e.target.value);
            });
        });

        // Listen to explanation textareas
        const explanations = document.querySelectorAll('textarea[id^="explanation_"]');
        console.log(`Found ${explanations.length} explanation textareas`);
        explanations.forEach(textarea => {
            textarea.addEventListener('input', (e) => {
                const questionIndex = parseInt(e.target.id.split('_')[1]);
                if (!this.userAnswers[questionIndex]) {
                    this.userAnswers[questionIndex] = {};
                }
                this.userAnswers[questionIndex].explanation = e.target.value;
                console.log(`✓ Explanation saved for question ${questionIndex}`);
            });
        });

        // Listen to number inputs (for game theory)
        const rootValues = document.querySelectorAll('input[type="number"][id^="root_value_"]');
        console.log(`Found ${rootValues.length} root_value inputs`);
        rootValues.forEach(input => {
            input.addEventListener('input', (e) => {
                const questionIndex = parseInt(e.target.id.split('_')[2]);
                if (!this.userAnswers[questionIndex]) {
                    this.userAnswers[questionIndex] = {};
                }
                this.userAnswers[questionIndex].root_value = e.target.value;
                console.log(`✓ Root value saved for question ${questionIndex}:`, e.target.value);
            });
        });

        const visitedLeaves = document.querySelectorAll('input[type="number"][id^="visited_leaves_"]');
        console.log(`Found ${visitedLeaves.length} visited_leaves inputs`);
        visitedLeaves.forEach(input => {
            input.addEventListener('input', (e) => {
                const questionIndex = parseInt(e.target.id.split('_')[2]);
                if (!this.userAnswers[questionIndex]) {
                    this.userAnswers[questionIndex] = {};
                }
                this.userAnswers[questionIndex].visited_leaves = e.target.value;
                console.log(`✓ Visited leaves saved for question ${questionIndex}:`, e.target.value);
            });
        });

        // Listen to CSP answer inputs
        const cspAnswers = document.querySelectorAll('textarea[id^="csp_answer_"]');
        console.log(`Found ${cspAnswers.length} CSP answer textareas`);
        cspAnswers.forEach(textarea => {
            textarea.addEventListener('input', (e) => {
                const questionIndex = parseInt(e.target.id.split('_')[2]);
                if (!this.userAnswers[questionIndex]) {
                    this.userAnswers[questionIndex] = {};
                }
                this.userAnswers[questionIndex].answer = e.target.value;
                console.log(`✓ CSP answer saved for question ${questionIndex}:`, e.target.value);
            });
        });

        console.log('✅ Answer listeners attached successfully');
    },

    renderQuestionInput(question, index) {
        // Determine question type from multiple possible fields
        const qType = question.topic || question.type || question.chapter_type || 'unknown';

        // For AI Types (MCQ)
        if (qType === 'ai_types' && question.options) {
            let html = '<div class="mcq-options">';
            question.options.forEach((opt, i) => {
                html += `
                    <div class="mcq-option">
                        <input type="radio" id="q${index}_${opt.key}" name="question_${index}" value="${opt.key}" class="mcq-radio">
                        <label for="q${index}_${opt.key}" class="mcq-label">
                            ${this.escapeHtml(opt.name)}
                        </label>
                    </div>
                `;
            });
            html += '</div>';
            html += `<div style="margin-top: 15px;">
                <label for="explanation_${index}">Explanation (optional):</label>
                <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
            </div>`;
            return html;
        }

        // For Knowledge Representation (MCQ)
        if (qType === 'knowledge_representation' && question.options) {
            let html = '<div class="mcq-options">';
            question.options.forEach((opt, i) => {
                html += `
                    <div class="mcq-option">
                        <input type="radio" id="q${index}_${opt.key}" name="question_${index}" value="${opt.key}" class="mcq-radio">
                        <label for="q${index}_${opt.key}" class="mcq-label">
                            ${this.escapeHtml(opt.name)}
                        </label>
                    </div>
                `;
            });
            html += '</div>';
            html += `<div style="margin-top: 15px;">
                <label for="explanation_${index}">Explanation (optional):</label>
                <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
            </div>`;
            return html;
        }

        // For search problems (MCQ)
        if (qType === 'search' && question.choices) {
            let html = '<div class="mcq-options">';
            const labels = ['A', 'B', 'C', 'D', 'E'];
            question.choices.forEach((choice, i) => {
                const label = labels[i] || String.fromCharCode(65 + i);
                html += `
                    <div class="mcq-option">
                        <input type="radio" id="q${index}_${choice.key}" name="question_${index}" value="${choice.key}" class="mcq-radio">
                        <label for="q${index}_${choice.key}" class="mcq-label">
                            <span class="option-key">${label})</span> ${this.escapeHtml(choice.name)}
                        </label>
                    </div>
                `;
            });
            html += '</div>';
            html += `<div style="margin-top: 15px;">
                <label for="explanation_${index}">Explanation:</label>
                <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
            </div>`;
            return html;
        }

        // For Nash (MCQ style)
        if (qType === 'nash' && question.choices) {
            let html = '<pre style="background:#1a1a1a; color:#e8e8e8; padding:12px; border-radius:6px; margin:15px 0;">';
            html += this.escapeHtml(question.matrix_text || '') + '</pre>';
            html += '<div class="mcq-options">';
            question.choices.forEach((choice, i) => {
                html += `
                    <div class="mcq-option">
                        <input type="radio" id="q${index}_opt${i}" name="question_${index}" value="${choice.key}" class="mcq-radio">
                        <label for="q${index}_opt${i}" class="mcq-label">
                            ${this.escapeHtml(choice.name)}
                        </label>
                    </div>
                `;
            });
            html += '</div>';
            html += `<div style="margin-top: 15px;">
                <label for="explanation_${index}">Explanation:</label>
                <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
            </div>`;
            return html;
        }

        // For game theory (minimax/alpha-beta)
        if (qType === 'game' || qType === 'minimax') {
            let html = '<pre style="background:#1a1a1a; color:#e8e8e8; padding:12px; border-radius:6px; margin:15px 0;">';
            html += this.escapeHtml(question.tree || '') + '</pre>';

            html += `
                <div style="display: flex; gap: 20px; margin-top: 15px;">
                    <div style="flex: 1;">
                        <label for="root_value_${index}">Root value:</label>
                        <input type="number" id="root_value_${index}" placeholder="e.g. 3" style="width: 100%; padding: 10px; border-radius: 8px; border: 1px solid var(--border-color); background: rgba(255,255,255,0.05); color: var(--text-primary);">
                    </div>
                    <div style="flex: 1;">
                        <label for="visited_leaves_${index}">Visited leaves:</label>
                        <input type="number" id="visited_leaves_${index}" placeholder="e.g. 4" style="width: 100%; padding: 10px; border-radius: 8px; border: 1px solid var(--border-color); background: rgba(255,255,255,0.05); color: var(--text-primary);">
                    </div>
                </div>
            `;

            html += `<div style="margin-top: 15px;">
                <label for="explanation_${index}">Explanation (optional):</label>
                <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
            </div>`;
            return html;
        }

        // For CSP
        if (qType === 'csp') {
            let html = '';
            if (question.problem_data && question.problem_data.constraints) {
                html += '<div style="background:#1a1a1a; color:#e8e8e8; padding:12px; border-radius:6px; margin:15px 0;">';
                html += `<strong>Variables:</strong> ${question.problem_data.variables.join(', ')}<br>`;
                html += `<strong>Domains:</strong> ${JSON.stringify(question.problem_data.domains)}<br>`;
                html += `<strong>Constraints:</strong><br>`;
                question.problem_data.constraints.forEach(c => {
                    let constraintText = '';
                    if (typeof c === 'string') {
                        constraintText = c;
                    } else if (c.text || c.description || c.constraint) {
                        constraintText = c.text || c.description || c.constraint;
                    } else if (c.type && c.var1 && c.var2) {
                        // Format constraint object as readable text
                        const operators = {
                            'gt': '>',
                            'lt': '<',
                            'eq': '=',
                            'neq': '≠',
                            'gte': '≥',
                            'lte': '≤',
                            'ne': '≠'
                        };
                        const op = operators[c.type] || c.type;
                        constraintText = `${c.var1} ${op} ${c.var2}`;
                    } else {
                        constraintText = JSON.stringify(c);
                    }
                    html += `&nbsp;&nbsp;- ${this.escapeHtml(constraintText)}<br>`;
                });
                html += '</div>';
            }

            return `
                ${html}
                <div style="margin-top: 15px;">
                    <label for="csp_answer_${index}">Your Answer (e.g., X1=2, X2=3):</label>
                    <textarea id="csp_answer_${index}" rows="4" placeholder="Enter your answer..."></textarea>
                </div>
                <div style="margin-top: 15px;">
                    <label for="explanation_${index}">Explanation:</label>
                    <textarea id="explanation_${index}" rows="3" placeholder="Explain your reasoning..."></textarea>
                </div>
            `;
        }

        return '';
    },

    validateAnswers(lang) {
        // Validate that all questions have answers
        for (let i = 0; i < this.currentTest.questions.length; i++) {
            const q = this.currentTest.questions[i];
            const ans = this.userAnswers[i];
            const qType = q.topic || q.type || q.chapter_type || 'unknown';

            // Check if answer exists at all
            if (!ans) {
                const card = document.getElementById(`question-card-${i}`);
                if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
                return lang === 'ro' ?
                    `Trebuie să răspunzi la întrebarea ${i + 1}` :
                    `You must answer question ${i + 1}`;
            }

            if (qType === 'ai_types') {
                if (!ans.answer) {
                    const card = document.getElementById(`question-card-${i}`);
                    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    return lang === 'ro' ?
                        `Trebuie să selectezi un răspuns la întrebarea ${i + 1} (Tipuri de AI)` :
                        `You must select an answer for question ${i + 1} (AI Types)`;
                }
            } else if (qType === 'knowledge_representation') {
                if (!ans.answer) {
                    const card = document.getElementById(`question-card-${i}`);
                    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });
                    return lang === 'ro' ?
                        `Trebuie să selectezi un răspuns la întrebarea ${i + 1} (Reprezentarea Cunoașterii)` :
                        `You must select an answer for question ${i + 1} (Knowledge Representation)`;
                }
            } else if (qType === 'search' || qType === 'nash') {
                if (!ans.answer) {
                    const questionType = qType === 'search' ?
                        (lang === 'ro' ? 'Problemă de căutare' : 'Search Problem') :
                        (lang === 'ro' ? 'Echilibru Nash' : 'Nash Equilibrium');

                    // Scroll to the unanswered question
                    const card = document.getElementById(`question-card-${i}`);
                    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });

                    return lang === 'ro' ?
                        `Trebuie să selectezi un răspuns la întrebarea ${i + 1} (${questionType})` :
                        `You must select an answer for question ${i + 1} (${questionType})`;
                }
            } else if (qType === 'game' || qType === 'minimax') {
                if (!ans.root_value || !ans.visited_leaves) {
                    // Scroll to the unanswered question
                    const card = document.getElementById(`question-card-${i}`);
                    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });

                    return lang === 'ro' ?
                        `Trebuie să completezi ambele câmpuri la întrebarea ${i + 1} (Game Theory)` :
                        `You must fill both fields for question ${i + 1} (Game Theory)`;
                }
            } else if (qType === 'csp') {
                if (!ans.answer) {
                    // Scroll to the unanswered question
                    const card = document.getElementById(`question-card-${i}`);
                    if (card) card.scrollIntoView({ behavior: 'smooth', block: 'center' });

                    return lang === 'ro' ?
                        `Trebuie să introduci un răspuns la întrebarea ${i + 1} (CSP Backtracking)` :
                        `You must provide an answer for question ${i + 1} (CSP Backtracking)`;
                }
            }
        }

        return null; // All answers are valid
    },

    async submitTest() {
        if (!this.currentTest) return;

        // userAnswers is already populated by event listeners in attachAnswerListeners()
        console.log('📋 Submitting test with userAnswers:', this.userAnswers);
        console.log('📊 Number of answers collected:', Object.keys(this.userAnswers).length);
        console.log('📊 Number of questions:', this.currentTest.questions.length);

        // Validate that all questions have answers
        const lang = localStorage.getItem('selectedLang') || 'en';
        const validationError = this.validateAnswers(lang);
        if (validationError) {
            this.notify(validationError, 'error');
            return;
        }

        // Disable all inputs and textareas after submit
        this.disableAllInputs();

        // Evaluate each question
        try {
            const results = await this.evaluateTest();
            this.displayResults(results);
        } catch (error) {
            console.error('Error evaluating test:', error);
            this.notify('Error evaluating test. Please try again.', 'error');
        }
    },

    disableAllInputs() {
        // Disable all radio buttons and checkboxes
        const radios = document.querySelectorAll('input[type="radio"], input[type="checkbox"]');
        radios.forEach(radio => {
            radio.disabled = true;
        });

        // Disable all textareas
        const textareas = document.querySelectorAll('textarea');
        textareas.forEach(textarea => {
            textarea.disabled = true;
            textarea.style.opacity = '0.6';
            textarea.style.backgroundColor = 'rgba(255,255,255,0.02)';
        });

        // Disable all input fields
        const inputs = document.querySelectorAll('input[type="number"], input[type="text"]');
        inputs.forEach(input => {
            input.disabled = true;
            input.style.opacity = '0.6';
            input.style.backgroundColor = 'rgba(255,255,255,0.02)';
        });
    },

    async evaluateTest() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const evaluations = [];

        for (let i = 0; i < this.currentTest.questions.length; i++) {
            const q = this.currentTest.questions[i];
            const userAns = this.userAnswers[i];

            // Determine question type from multiple possible fields
            const qType = q.topic || q.type || q.chapter_type || 'unknown';

            console.log(`📊 Evaluating question ${i} (${qType}):`, { question: q, userAnswer: userAns });

            // Check if user answered this question
            if (!userAns) {
                results.push({
                    score_percent: 0,
                    feedback: lang === 'ro' ? 'Niciun răspuns furnizat' : 'No answer provided',
                    is_correct: false
                });
                continue;
            }

            try {
                let result;

                if (qType === 'ai_types') {
                    if (!userAns.answer) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să selectezi un răspuns' : 'You must select an answer',
                            is_correct_choice: false,
                            user_answer: { key: null, name: 'No answer provided' },
                            correct_answer: { key: null, name: 'Unknown' },
                            golden_explanation: 'Please select an answer to continue.'
                        };
                    } else {
                        const payload = {
                            question_key: q.question_key,
                            user_answer_key: userAns.answer,
                            user_explanation: userAns.explanation || '',
                            lang
                        };
                        const response = await fetch(`${this.API_BASE_URL}/questions/solve/ai-types`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(payload)
                        });
                        result = await response.json();
                    }
                } else if (qType === 'knowledge_representation') {
                    if (!userAns.answer) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să selectezi un răspuns' : 'You must select an answer',
                            is_correct_choice: false,
                            user_answer: { key: null, name: 'No answer provided' },
                            correct_answer: { key: null, name: 'Unknown' },
                            golden_explanation: 'Please select an answer to continue.'
                        };
                    } else {
                        const payload = {
                            question_key: q.question_key,
                            user_answer_key: userAns.answer,
                            user_explanation: userAns.explanation || '',
                            lang
                        };
                        const response = await fetch(`${this.API_BASE_URL}/questions/solve/knowledge-representation`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(payload)
                        });
                        result = await response.json();
                    }
                } else if (qType === 'search') {
                    // Validate that an answer was selected
                    if (!userAns.answer) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să selectezi un răspuns' : 'You must select an answer',
                            is_correct_choice: false,
                            user_answer: { key: null, name: 'No answer provided' },
                            correct_answer: { key: null, name: 'Unknown' },
                            golden_explanation: 'Please select an answer to continue.'
                        };
                    } else {
                        const payload = {
                            problem_key: q.problem_key || q.question || q.key,
                            user_answer_key: userAns.answer,
                            user_explanation: userAns.explanation || '',
                            lang
                        };
                        console.log('📤 Sending search evaluation request:', payload);

                        const response = await fetch(`${this.API_BASE_URL}/questions/solve/search-problem-identification`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify(payload)
                        });

                        console.log('📥 Search evaluation response status:', response.status);
                        if (!response.ok) {
                            const errorText = await response.text();
                            console.error('❌ Search evaluation failed:', errorText);
                        }
                        result = await response.json();
                        console.log('✅ Search evaluation result:', result);

                        // Store correct answer info for display
                        result.correct_answer_key = result.correct_answer_key || result.correct_answer;
                    }
                } else if (qType === 'nash') {
                    // Validate that an answer was selected
                    if (!userAns.answer) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să selectezi un răspuns' : 'You must select an answer',
                            is_correct_choice: false,
                            user_answer: { key: null, name: 'No answer provided' },
                            correct_answer: { key: null, name: 'Unknown' },
                            golden_explanation: 'Please select an answer to continue.'
                        };
                    } else {
                        const response = await fetch(`${this.API_BASE_URL}/game-theory/nash-eval`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                game_matrix: q.matrix_json,
                                rows: q.rows,
                                cols: q.cols,
                                user_answer_key: userAns.answer,
                                user_explanation: userAns.explanation,
                                problem_key: q.problem_key,
                                lang
                            })
                        });
                        result = await response.json();
                    }
                } else if (qType === 'game' || qType === 'minimax') {
                    // Validate that required fields are provided
                    if (!userAns.root_value || !userAns.visited_leaves) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să completezi ambele câmpuri' : 'You must fill both fields',
                            is_correct: false
                        };
                    } else {
                        // For minimax/alpha-beta (not varied)
                        const response = await fetch(`${this.API_BASE_URL}/game-theory/minimax-eval`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                tree: q.tree,
                                user_root_value: parseInt(userAns.root_value),
                                user_visited_leaves: parseInt(userAns.visited_leaves)
                            })
                        });
                        const data = await response.json();
                        // Convert to expected format
                        result = {
                            score_percent: data.root_value === parseInt(userAns.root_value) &&
                                data.visited_leaves === parseInt(userAns.visited_leaves) ? 100 :
                                data.root_value === parseInt(userAns.root_value) ? 50 : 0,
                            feedback: `Expected: root=${data.root_value}, leaves=${data.visited_leaves}`,
                            is_correct: data.root_value === parseInt(userAns.root_value) &&
                                data.visited_leaves === parseInt(userAns.visited_leaves)
                        };
                    }
                } else if (qType === 'csp') {
                    // Validate that an answer was provided
                    if (!userAns.answer) {
                        result = {
                            score_percent: 0,
                            feedback: lang === 'ro' ? 'Trebuie să introduci un răspuns' : 'You must provide an answer',
                            is_correct_choice: false,
                            user_answer: { key: null, name: 'No answer provided' },
                            correct_answer: { key: null, name: 'Unknown' },
                            golden_explanation: 'Please provide an answer to continue.'
                        };
                    } else {
                        const response = await fetch(`${this.API_BASE_URL}/csp/backtracking-eval`, {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({
                                problem_data: q.problem_data,
                                algorithm_result: q.algorithm_result,
                                user_answer: userAns.answer,
                                user_explanation: userAns.explanation,
                                problem_key: q.problem_key,
                                lang
                            })
                        });
                        result = await response.json();
                    }
                }

                evaluations.push({
                    topic: qType,
                    result: result,
                    questionIndex: i
                });
            } catch (error) {
                console.error(`❌ Error evaluating question ${i}:`, error);
                console.error('Error details:', error.message, error.stack);
                evaluations.push({
                    topic: qType,
                    result: { score_percent: 0, feedback: `Evaluation error: ${error.message}` },
                    questionIndex: i
                });
            }
        }

        return evaluations;
    },

    displayResults(evaluations) {
        const resultsDiv = document.getElementById('test-results');
        const scoreDisplay = document.getElementById('test-score-display');
        const feedbackDetails = document.getElementById('test-feedback-details');
        const lang = localStorage.getItem('selectedLang') || 'en';

        if (!resultsDiv || !scoreDisplay || !feedbackDetails) return;

        // Calculate average score
        const totalScore = evaluations.reduce((sum, ev) => sum + (ev.result.score_percent || 0), 0);
        const avgScore = Math.round(totalScore / evaluations.length);

        scoreDisplay.innerHTML = `<span class="${avgScore >= 70 ? 'score-good' : 'score-poor'}">${avgScore}%</span>`;

        // Display individual results
        let html = '';
        const topicNames = {
            search: '🔍 Search Problems',
            nash: '⚖️ Nash Equilibrium',
            game: '🎮 Game Theory',
            csp: '🧩 CSP Backtracking'
        };

        const labels = {
            yourAnswer: lang === 'ro' ? 'Răspunsul tău' : 'Your Answer',
            correctAnswer: lang === 'ro' ? 'Răspuns corect' : 'Correct Answer',
            score: lang === 'ro' ? 'Scor' : 'Score',
            feedback: lang === 'ro' ? 'Feedback' : 'Feedback'
        };

        evaluations.forEach(ev => {
            const score = ev.result.score_percent || 0;
            const question = this.currentTest.questions[ev.questionIndex];
            const userAnswer = this.userAnswers[ev.questionIndex];

            // Get correct answer based on topic
            let correctAnswerHtml = '';
            let yourAnswerHtml = '';

            if (ev.topic === 'search') {
                // Find user's choice
                const userChoice = question.choices?.find(c => c.key === userAnswer?.answer);

                // Find the correct choice - prioritize saved correct answer from generation
                let correctChoice = question.choices?.find(c => c.is_correct);

                console.log('Search answer debug:', {
                    correctChoice,
                    userAnswer,
                    userChoice,
                    savedCorrectName: question.correct_answer_name,
                    savedCorrectKey: question.correct_answer_key,
                    allChoices: question.choices,
                    result: ev.result
                });

                // User answer display
                if (userChoice && userChoice.name) {
                    yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> ${this.escapeHtml(userChoice.name)}</p>`;
                } else if (userAnswer?.answer) {
                    yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> ${this.escapeHtml(userAnswer.answer)}</p>`;
                } else {
                    yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> <span style="color: #e74c3c;">No answer provided</span></p>`;
                }

                // Correct answer display - ALWAYS show it from saved data
                if (correctChoice && correctChoice.name) {
                    correctAnswerHtml = `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(correctChoice.name)}</p>`;
                } else if (question.correct_answer_name) {
                    correctAnswerHtml = `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(question.correct_answer_name)}</p>`;
                } else {
                    // Last resort: try from evaluation result
                    let correctAnswerKey = null;
                    let correctAnswerName = null;

                    // Handle correct_answer as object
                    if (ev.result?.correct_answer && typeof ev.result.correct_answer === 'object') {
                        correctAnswerKey = ev.result.correct_answer.key;
                        correctAnswerName = ev.result.correct_answer.name;
                    } else {
                        correctAnswerKey = ev.result?.correct_answer_key || ev.result?.correct_answer;
                    }

                    if (correctAnswerName) {
                        correctAnswerHtml = `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(correctAnswerName)}</p>`;
                    } else if (correctAnswerKey) {
                        const fallbackChoice = question.choices?.find(c => c.key === correctAnswerKey);
                        if (fallbackChoice) {
                            correctAnswerHtml = `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(fallbackChoice.name)}</p>`;
                        }
                    }
                }
            } else if (ev.topic === 'nash') {
                const correctAnswerObj = ev.result.correct_answer;
                const correctAnswerName = typeof correctAnswerObj === 'object' ? (correctAnswerObj?.name || correctAnswerObj?.key || 'Unknown') : correctAnswerObj;
                yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> ${this.escapeHtml(userAnswer.answer || 'N/A')}</p>`;
                correctAnswerHtml = correctAnswerName ? `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(correctAnswerName)}</p>` : '';
            } else if (ev.topic === 'game') {
                yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> Root value: ${userAnswer.root_value || 'N/A'}, Visited leaves: ${userAnswer.visited_leaves || 'N/A'}</p>`;
                if (ev.result.feedback) {
                    // Extract correct answer from feedback (format: "Expected: root=X, leaves=Y")
                    const match = ev.result.feedback.match(/root=(\d+).*leaves=(\d+)/);
                    if (match) {
                        correctAnswerHtml = `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> Root value: ${match[1]}, Visited leaves: ${match[2]}</p>`;
                    }
                }
            } else if (ev.topic === 'csp') {
                yourAnswerHtml = `<p><strong>${labels.yourAnswer}:</strong> ${this.escapeHtml(userAnswer.answer || 'N/A')}</p>`;
                const correctAnswerObj = ev.result.correct_answer || ev.result.expected_answer;
                const correctAnswerName = typeof correctAnswerObj === 'object' ? (correctAnswerObj?.name || correctAnswerObj?.key || 'Unknown') : correctAnswerObj;
                correctAnswerHtml = correctAnswerName ? `<p style="color: #27ae60;"><strong>${labels.correctAnswer}:</strong> ${this.escapeHtml(correctAnswerName)}</p>` : '';
            }

            // Generate detailed feedback
            let feedbackText = ev.result.feedback || ev.result.message || '';
            let feedbackHtml = '';

            if (!feedbackText || feedbackText === 'No feedback') {
                // Generate feedback based on score
                if (score >= 90) {
                    feedbackText = lang === 'ro' ?
                        '✅ Excelent! Răspuns complet corect.' :
                        '✅ Excellent! Completely correct answer.';
                } else if (score >= 70) {
                    feedbackText = lang === 'ro' ?
                        '✓ Bine! Răspuns parțial corect.' :
                        '✓ Good! Partially correct answer.';
                } else if (score > 0) {
                    feedbackText = lang === 'ro' ?
                        '⚠️ Răspuns parțial incorect. Verifică explicația corectă.' :
                        '⚠️ Partially incorrect answer. Check the correct explanation.';
                } else {
                    feedbackText = lang === 'ro' ?
                        '❌ Răspuns incorect. Studiază soluția corectă pentru a înțelege conceptele.' :
                        '❌ Incorrect answer. Study the correct solution to understand the concepts.';
                }
            }

            feedbackHtml = `<p><strong>${labels.feedback}:</strong> ${this.escapeHtml(feedbackText)}</p>`;

            // Add explanation if available (use golden_explanation, not user_explanation)
            let explanationText = ev.result.golden_explanation || ev.result.explanation;

            // If explanation is an object, try to convert to string
            if (typeof explanationText === 'object') {
                explanationText = JSON.stringify(explanationText);
            }

            // Validate that explanation is not empty or just random characters
            explanationText = String(explanationText || '').trim();

            if (explanationText && explanationText.length > 3) {
                feedbackHtml += `<div class="explanation" style="margin-top: 10px; padding: 10px; background: rgba(39, 174, 96, 0.1); border-left: 3px solid #27ae60; border-radius: 4px;">
                    <strong>${lang === 'ro' ? 'Explicație:' : 'Explanation:'}</strong><br>
                    ${this.escapeHtml(explanationText)}
                </div>`;
            }

            html += `
                <div class="question-card" style="margin-bottom: 20px;">
                    <h4>${topicNames[ev.topic]}</h4>
                    <p><strong>${labels.score}:</strong> <span style="color: ${score >= 70 ? '#27ae60' : '#e74c3c'}; font-weight: bold;">${score}%</span></p>
                    ${yourAnswerHtml}
                    ${correctAnswerHtml}
                    ${feedbackHtml}
                </div>
            `;
        });

        feedbackDetails.innerHTML = html;
        resultsDiv.classList.remove('hidden');

        // Scroll to results
        resultsDiv.scrollIntoView({ behavior: 'smooth' });
    },

    downloadPDF() {
        if (!this.currentTest) {
            this.notify('Please generate a test first', 'warning');
            return;
        }

        const lang = localStorage.getItem('selectedLang') || 'en';
        const title = lang === 'ro' ? 'Test Cunoștințe AI' : 'AI Knowledge Test';

        // Check if jsPDF is loaded
        if (typeof window.jspdf === 'undefined') {
            console.error('jsPDF library not loaded');
            this.notify('PDF library not loaded. Downloading as text file instead.', 'warning');
            this.downloadAsText();
            return;
        }

        try {
            const { jsPDF } = window.jspdf;
            const doc = new jsPDF();

            let yPos = 20;
            const margin = 15;
            const pageWidth = doc.internal.pageSize.getWidth();
            const maxWidth = pageWidth - (margin * 2);

            // Helper function to convert Romanian characters to closest ASCII equivalents for PDF
            const normalizeForPDF = (text) => {
                if (!text) return '';
                return String(text)
                    .replace(/ă/g, 'a')
                    .replace(/Ă/g, 'A')
                    .replace(/â/g, 'a')
                    .replace(/Â/g, 'A')
                    .replace(/î/g, 'i')
                    .replace(/Î/g, 'I')
                    .replace(/ș/g, 's')
                    .replace(/Ș/g, 'S')
                    .replace(/ț/g, 't')
                    .replace(/Ț/g, 'T')
                    .replace(/≠/g, '!=')
                    .replace(/≥/g, '>=')
                    .replace(/≤/g, '<=')
                    .replace(/×/g, 'x')
                    .replace(/·/g, '*');
            };

            // Title
            doc.setFontSize(18);
            doc.setFont('helvetica', 'bold');
            doc.text(normalizeForPDF(title), margin, yPos);
            yPos += 15;

            // Date
            doc.setFontSize(10);
            doc.setFont('helvetica', 'normal');
            const currentDate = new Date().toLocaleDateString();
            doc.text(`Generated: ${currentDate}`, margin, yPos);
            yPos += 15;

            const topicNames = {
                search: 'Search Problems',
                nash: 'Nash Equilibrium',
                game: 'Game Theory',
                csp: 'CSP Backtracking'
            };

            this.currentTest.questions.forEach((q, idx) => {
                // Check if we need a new page - more aggressive page breaks
                if (yPos > 230) {
                    doc.addPage();
                    yPos = 20;
                }

                // Question header
                doc.setFontSize(14);
                doc.setFont('helvetica', 'bold');
                const questionTitle = `Question ${idx + 1}: ${topicNames[q.topic]}`;
                doc.text(questionTitle, margin, yPos);
                yPos += 8;

                // Question text
                doc.setFontSize(11);
                doc.setFont('helvetica', 'normal');
                const questionText = q.question || q.question_text || q.scenario || q.problem_description || 'No question text';
                const lines = doc.splitTextToSize(normalizeForPDF(questionText), maxWidth);
                doc.text(lines, margin, yPos);
                yPos += (lines.length * 6) + 5;

                // Add choices for search problems
                if (q.topic === 'search' && q.choices && Array.isArray(q.choices)) {
                    const labels = ['A', 'B', 'C', 'D', 'E'];
                    q.choices.forEach((choice, choiceIdx) => {
                        if (yPos > 250) {
                            doc.addPage();
                            yPos = 20;
                        }
                        const label = labels[choiceIdx] || String.fromCharCode(65 + choiceIdx);
                        const choiceText = `${label}) ${normalizeForPDF(choice.name)}`;
                        const choiceLines = doc.splitTextToSize(choiceText, maxWidth - 5);
                        doc.text(choiceLines, margin + 5, yPos);
                        yPos += (choiceLines.length * 5) + 2;
                    });
                }

                // Add matrix for Nash
                if (q.topic === 'nash' && q.matrix_text) {
                    if (yPos > 220) {
                        doc.addPage();
                        yPos = 20;
                    }
                    doc.setFontSize(9);
                    doc.setFont('courier', 'normal');
                    const matrixLines = normalizeForPDF(q.matrix_text).split('\n');
                    matrixLines.forEach(line => {
                        if (yPos > 270) {
                            doc.addPage();
                            yPos = 20;
                        }
                        doc.text(line, margin, yPos);
                        yPos += 4;
                    });
                    doc.setFont('helvetica', 'normal');
                }

                // Add tree for game theory
                if (q.topic === 'game' && q.tree) {
                    if (yPos > 220) {
                        doc.addPage();
                        yPos = 20;
                    }
                    doc.setFontSize(9);
                    doc.setFont('courier', 'normal');
                    const treeLines = q.tree.split('\n');
                    treeLines.forEach(line => {
                        if (yPos > 270) {
                            doc.addPage();
                            yPos = 20;
                        }
                        doc.text(line, margin, yPos);
                        yPos += 4;
                    });
                    doc.setFont('helvetica', 'normal');
                }

                yPos += 10; // Space between questions
            });

            // Add a blank page at the end
            doc.addPage();

            // Save PDF
            doc.save(`AI_Test_${Date.now()}.pdf`);
            this.notify('Test downloaded successfully as PDF!', 'success');

        } catch (error) {
            console.error('Error generating PDF:', error);
            this.notify('Error generating PDF. Downloading as text file.', 'error');
            this.downloadAsText();
        }
    },

    downloadAsText() {
        const lang = localStorage.getItem('selectedLang') || 'en';
        const title = lang === 'ro' ? 'Test Cunoștințe AI' : 'AI Knowledge Test';

        let pdfContent = `${title}\n${'='.repeat(50)}\n\n`;

        const topicNames = {
            search: 'Search Problems',
            nash: 'Nash Equilibrium',
            game: 'Game Theory',
            csp: 'CSP Backtracking'
        };

        this.currentTest.questions.forEach((q, idx) => {
            pdfContent += `Question ${idx + 1}: ${topicNames[q.topic]}\n`;
            pdfContent += '-'.repeat(50) + '\n';
            const questionText = q.question || q.question_text || q.scenario || q.problem_description || '';
            pdfContent += questionText + '\n\n';

            if (q.topic === 'search' && q.choices && Array.isArray(q.choices)) {
                const labels = ['A', 'B', 'C', 'D', 'E'];
                q.choices.forEach((choice, choiceIdx) => {
                    const label = labels[choiceIdx] || String.fromCharCode(65 + choiceIdx);
                    pdfContent += `${label}) ${choice.name}\n`;
                });
            }

            if (q.topic === 'nash' && q.matrix_text) {
                pdfContent += q.matrix_text + '\n';
            }

            if (q.topic === 'game' && q.tree) {
                pdfContent += q.tree + '\n';
            }

            pdfContent += '\n\n';
        });

        // Create downloadable text file
        const blob = new Blob([pdfContent], { type: 'text/plain' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = `AI_Test_${Date.now()}.txt`;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        URL.revokeObjectURL(url);
    },

    escapeHtml(text) {
        if (text === null || text === undefined) return '';
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    }
};

document.addEventListener('DOMContentLoaded', () => {
    if (typeof router !== 'undefined' && router !== null) {
        router.addRoute('/', () => HomePage.init());
        router.addRoute('/ai-types', () => AITypesPage.init());
        router.addRoute('/knowledge-representation', () => KnowledgeRepresentationPage.init());
        router.addRoute('/search-problems', () => SearchProblemsPage.init());
        router.addRoute('/nash-equilibrium', () => NashEquilibriumPage.init());
        router.addRoute('/game-theory', () => GameTheoryPage.init());
        router.addRoute('/questions/game-theory', () => GameTheoryPage.init());
        router.addRoute('/csp-backtracking', () => CSPBacktrackingPage.init());
        router.addRoute('/ask-ai', () => AskAIPage.init());
        router.addRoute('/test-generator', () => GenerateTestPage.init());
        router.init();
    }
});

// ============ ASK AI PAGE COMPONENT ============

const AskAIPage = {
    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        app.innerHTML = `
            <section id="askAISection" class="ask-ai-container">
                <div class="container" style="max-width: 800px; margin: 0 auto;">
                    <h2>Ask AI Assistant</h2>
                    <p class="subtitle">Have a question about AI topics? Ask our intelligent assistant!</p>
                    
                    <div class="ask-ai-box">
                        <textarea 
                            id="aiQuestion" 
                            class="question-input" 
                            placeholder="Ask a question about Game Theory, Search Problems, or Constraint Satisfaction... For example: 'What is minimax algorithm?' or 'How does alpha-beta pruning work?'"
                            rows="5"
                        ></textarea>
                        
                        <div class="answer-type-selector">
                            <label for="answerType" class="answer-type-label">Answer style</label>
                            <select id="answerType" class="answer-type-select">
                                <option value="brief">Brief (1-2 sentences)</option>
                                <option value="detailed" selected>Detailed (with examples)</option>
                            </select>
                        </div>
                        
                        <button id="askAIBtn" class="btn btn-primary btn-ask-ai">
                            <span class="btn-text">Ask AI</span>
                            <span class="spinner" id="askSpinner" style="display:none;"></span>
                        </button>
                    </div>
                    
                    <div id="validationFeedback" class="feedback-box" style="display:none;"></div>
                    
                    <div id="aiAnswerBox" class="answer-box" style="display:none;">
                        <div class="answer-header">
                            <h3>AI Response</h3>
                            <button class="btn-copy" id="copyAnswerBtn">Copy Answer</button>
                        </div>
                        <div id="aiAnswer" class="answer-content"></div>
                        <div class="confidence-bar">
                            <span>Relevance Score:</span>
                            <div class="bar">
                                <div id="confidenceBar" class="fill"></div>
                            </div>
                            <span id="confidencePercent"></span>
                        </div>
                    </div>
                    
                    <div id="aiErrorBox" class="error-box" style="display:none;">
                        <strong>Cannot Answer This Question</strong>
                        <p id="errorMessage"></p>
                        <small>This AI assistant is specialized in Game Theory, Search Problems, and Constraint Satisfaction. Try asking about algorithms like Minimax, Backtracking, or CSP.</small>
                    </div>
                </div>
            </section>
        `;
    },

    attachEventListeners() {
        const askBtn = document.getElementById('askAIBtn');
        const aiQuestion = document.getElementById('aiQuestion');
        const copyBtn = document.getElementById('copyAnswerBtn');

        askBtn.addEventListener('click', () => this.askAI());
        aiQuestion.addEventListener('keydown', (e) => {
            if (e.ctrlKey && e.key === 'Enter') this.askAI();
        });
        copyBtn.addEventListener('click', () => this.copyAnswer());
    },

    async askAI() {
        const question = document.getElementById('aiQuestion').value.trim();

        if (!question) {
            alert('Please enter a question first!');
            return;
        }

        // Reset UI
        document.getElementById('aiAnswerBox').style.display = 'none';
        document.getElementById('aiErrorBox').style.display = 'none';
        document.getElementById('validationFeedback').style.display = 'none';

        // Show loading
        const btn = document.getElementById('askAIBtn');
        const spinner = document.getElementById('askSpinner');
        btn.disabled = true;
        spinner.style.display = 'inline-block';

        try {
            // Step 1: Validate question
            const validationResponse = await fetch('http://127.0.0.1:5000/api/ai/validate-question', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ question })
            });

            const validation = await validationResponse.json();

            // Show validation feedback
            const feedbackBox = document.getElementById('validationFeedback');
            feedbackBox.style.display = 'block';
            feedbackBox.innerHTML = validation.is_valid
                ? `<div class="feedback-item success"><span>✓</span> ${validation.reason} (${Math.round(validation.confidence * 100)}% relevant)</div>`
                : `<div class="feedback-item error"><span>✗</span> ${validation.reason}</div>`;

            if (!validation.is_valid) {
                this.showAIError(validation.reason);
                return;
            }

            // Step 2: Get AI answer
            const answerTypeSelect = document.getElementById('answerType');
            const answerType = answerTypeSelect ? answerTypeSelect.value : 'detailed';

            const answerResponse = await fetch('http://127.0.0.1:5000/api/ai/answer', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    question,
                    answer_type: answerType
                })
            });

            if (!answerResponse.ok) {
                const error = await answerResponse.json();
                this.showAIError(error.error || 'Failed to get answer');
                return;
            }

            const result = await answerResponse.json();
            this.displayAIAnswer(result);

        } catch (error) {
            console.error('Error:', error);
            this.showAIError('Network error. Please ensure the API server is running on http://127.0.0.1:5000');
        } finally {
            btn.disabled = false;
            spinner.style.display = 'none';
        }
    },

    displayAIAnswer(result) {
        document.getElementById('aiAnswerBox').style.display = 'block';
        document.getElementById('aiAnswer').textContent = result.answer;

        const confidence = result.confidence || 0.5;
        const confidencePercent = Math.round(confidence * 100);
        document.getElementById('confidenceBar').style.width = `${confidencePercent}%`;
        document.getElementById('confidencePercent').textContent = `${confidencePercent}%`;
    },

    showAIError(errorMessage) {
        document.getElementById('aiErrorBox').style.display = 'block';
        document.getElementById('errorMessage').textContent = errorMessage;
    },

    copyAnswer() {
        const answer = document.getElementById('aiAnswer').textContent;
        navigator.clipboard.writeText(answer).then(() => {
            const btn = document.getElementById('copyAnswerBtn');
            const originalText = btn.textContent;
            btn.textContent = 'Copied!';
            setTimeout(() => { btn.textContent = originalText; }, 2000);
        });
    }
};


// ============ CSP Backtracking Page ============

const CSPBacktrackingPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    currentProblemKey: '',
    currentProblemData: null,
    currentAlgorithmResult: null,

    init() {
        this.render();
        this.attachEventListeners();
    },

    render() {
        const app = document.getElementById('app');
        const lang = localStorage.getItem('selectedLang') || 'en';

        const translations = {
            en: {
                title: "CSP Backtracking (FC, MRV, AC-3)",
                language: "Language:",
                generateBtn: "Generate New Question",
                backBtn: "Back to Home",
                answerLabel: "Your Answer (e.g., X2=3, X3=1):",
                answerPlaceholder: "Enter assignment...",
                explainLabel: "Explain your solution:",
                explainPlaceholder: "Describe how you solved it...",
                submitBtn: "Submit Answer",
                revealBtn: "Reveal Correct Answer"
            },
            ro: {
                title: "CSP Backtracking (FC, MRV, AC-3)",
                language: "Limbă:",
                generateBtn: "Generează întrebare nouă",
                backBtn: "Înapoi la Home",
                answerLabel: "Răspunsul tău (ex: X2=3, X3=1):",
                answerPlaceholder: "Introdu asignarea...",
                explainLabel: "Explică soluția:",
                explainPlaceholder: "Descrie cum ai rezolvat...",
                submitBtn: "Trimite răspuns",
                revealBtn: "Afișează răspuns corect"
            }
        };

        const t = translations[lang] || translations['en'];

        app.innerHTML = `
            <div class="container">
                <h2>${t.title}</h2>
                <div class="controls">
                    <label for="csp-lang-select">${t.language}</label>
                    <select id="csp-lang-select">
                        <option value="en" ${lang === 'en' ? 'selected' : ''}>English</option>
                        <option value="ro" ${lang === 'ro' ? 'selected' : ''}>Romanian</option>
                    </select>
                    <button id="csp-generate-btn">${t.generateBtn}</button>
                    <button id="csp-back-home-btn" style="background: #95a5a6;">${t.backBtn}</button>
                </div>

                <div id="csp-question-area" class="hidden" style="margin-top: 30px;">
                    <div id="csp-question-text" style="white-space: pre-line; line-height: 1.6; background: #1a1a1a; color: #e8e8e8; padding: 20px; border-radius: 8px; border-left: 4px solid #f39c12;"></div>
                    <button id="csp-download-question-pdf" style="background: #9b59b6; color: white; margin-top: 10px;">📄 Download Question as PDF</button>
                    
                    <div style="margin-top: 30px;">
                        <label for="csp-answer-input" style="font-weight: bold;">${t.answerLabel}</label>
                        <input type="text" id="csp-answer-input" placeholder="${t.answerPlaceholder}" style="width: 100%; padding: 10px; margin-top: 10px; font-size: 16px; border: 2px solid #ddd; border-radius: 4px;">
                    </div>

                    <div style="margin-top: 20px;">
                        <label for="csp-explanation-input" style="font-weight: bold;">${t.explainLabel}</label>
                        <textarea id="csp-explanation-input" rows="5" placeholder="${t.explainPlaceholder}" style="width: 100%; padding: 10px; margin-top: 10px; font-size: 16px; background: #1a1a1a; color: #e8e8e8; border: 2px solid #444; border-radius: 4px;"></textarea>
                    </div>

                    <button id="csp-submit-btn" style="margin-top: 20px; padding: 12px 30px; font-size: 16px;">${t.submitBtn}</button>
                </div>

                <div id="csp-result-area" class="hidden" style="margin-top: 30px; padding: 20px; background: #e8f5e9; border-radius: 8px; border-left: 4px solid #27ae60;">
                    <h3>Result</h3>
                    <div id="csp-result-text"></div>
                    <button id="csp-reveal-btn" style="margin-top: 15px;">${t.revealBtn}</button>
                    <div id="csp-golden-area" class="hidden" style="margin-top: 15px; padding: 15px; background: #fff3cd; border-radius: 4px;"></div>
                    <button id="csp-download-evaluation-pdf" style="background: #16a085; color: white; margin-top: 15px;">📊 Download Evaluation as PDF</button>
                </div>
            </div>
        `;
    },

    attachEventListeners() {
        const langSelect = document.getElementById('csp-lang-select');
        const generateBtn = document.getElementById('csp-generate-btn');
        const submitBtn = document.getElementById('csp-submit-btn');
        const revealBtn = document.getElementById('csp-reveal-btn');
        const backBtn = document.getElementById('csp-back-home-btn');
        const downloadQuestionBtn = document.getElementById('csp-download-question-pdf');
        const downloadEvaluationBtn = document.getElementById('csp-download-evaluation-pdf');

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                localStorage.setItem('selectedLang', e.target.value);
                this.render();
                this.attachEventListeners();
            });
        }

        if (generateBtn) {
            generateBtn.addEventListener('click', () => this.generateQuestion());
        }

        if (submitBtn) {
            submitBtn.addEventListener('click', () => this.submitAnswer());
        }

        if (revealBtn) {
            revealBtn.addEventListener('click', () => {
                const goldenArea = document.getElementById('csp-golden-area');
                goldenArea.classList.toggle('hidden');
            });
        }

        if (backBtn) {
            backBtn.addEventListener('click', () => {
                window.location.hash = '#/';
            });
        }

        if (downloadQuestionBtn) {
            downloadQuestionBtn.addEventListener('click', () => {
                if (this.currentQuestionData) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadQuestionPDF(this.currentQuestionData, lang);
                }
            });
        }

        if (downloadEvaluationBtn) {
            downloadEvaluationBtn.addEventListener('click', () => {
                if (this.currentQuestionData && this.currentUserAnswer && this.currentEvaluation) {
                    const lang = localStorage.getItem('selectedLang') || 'en';
                    PDFUtils.downloadEvaluationPDF(this.currentQuestionData, this.currentUserAnswer, this.currentEvaluation, lang);
                }
            });
        }
    },

    async generateQuestion() {
        const lang = localStorage.getItem('selectedLang') || 'en';

        try {
            const response = await fetch(`${this.API_BASE_URL}/questions/generate/csp-backtracking?lang=${lang}`);
            if (!response.ok) throw new Error('Failed to generate question');

            const data = await response.json();
            this.displayQuestion(data);
        } catch (error) {
            console.error('Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error generating question. Please check the backend server.');
            }
        }
    },

    displayQuestion(data) {
        this.currentProblemKey = data.problem_key;
        this.currentQuestionData = data;
        this.currentProblemData = data.problem_data;
        this.currentAlgorithmResult = data.algorithm_result;

        document.getElementById('csp-question-text').innerHTML = data.question_text;
        document.getElementById('csp-question-area').classList.remove('hidden');
        document.getElementById('csp-result-area').classList.add('hidden');
        document.getElementById('csp-answer-input').value = '';
        document.getElementById('csp-explanation-input').value = '';
    },

    async submitAnswer() {
        const answerInput = document.getElementById('csp-answer-input');
        const explanationInput = document.getElementById('csp-explanation-input');
        const lang = localStorage.getItem('selectedLang') || 'en';

        if (!answerInput.value.trim()) {
            const msg = lang === 'ro' ? 'Introdu un răspuns.' : 'Enter an answer.';
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning(msg);
            }
            return;
        }

        // Store user answer for PDF
        this.currentUserAnswer = {
            answer: answerInput.value.trim(),
            explanation: explanationInput.value.trim()
        };

        // Validate that we have problem data
        if (!this.currentProblemData || !this.currentAlgorithmResult) {
            const msg = lang === 'ro' ? 'Generează o întrebare mai întâi.' : 'Generate a question first.';
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning(msg);
            }
            return;
        }

        this.currentUserAnswer = {
            answer: answerInput.value.trim(),
            explanation: explanationInput.value.trim()
        };

        const payload = {
            problem_data: this.currentProblemData,
            algorithm_result: this.currentAlgorithmResult,
            user_answer: answerInput.value.trim(),
            user_explanation: explanationInput.value.trim(),
            problem_key: this.currentProblemKey,
            lang: lang
        };

        console.log('Sending payload:', payload); // Debug log

        try {
            const response = await fetch(`${this.API_BASE_URL}/csp/backtracking-eval`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(payload)
            });

            if (!response.ok) {
                const errorData = await response.json();
                console.error('Backend error:', errorData);
                throw new Error(errorData.error || 'Evaluation failed');
            }

            const result = await response.json();
            this.displayResult(result, lang);
        } catch (error) {
            console.error('Error:', error);
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.error('Error evaluating answer: ' + error.message);
            }
        }
    },

    displayResult(result, lang) {
        this.currentEvaluation = result;

        const resultArea = document.getElementById('csp-result-area');
        const resultText = document.getElementById('csp-result-text');
        const goldenArea = document.getElementById('csp-golden-area');

        const statusText = result.is_correct ?
            (lang === 'ro' ? '✓ Corect!' : '✓ Correct!') :
            (lang === 'ro' ? '✗ Greșit!' : '✗ Wrong!');
        const scoreLabel = lang === 'ro' ? 'Scor' : 'Score';
        const correctLabel = lang === 'ro' ? 'Răspuns corect' : 'Correct answer';

        resultText.innerHTML = `
            <div style="font-size: 18px; font-weight: bold; color: ${result.is_correct ? '#27ae60' : '#e74c3c'};">${statusText}</div>
            <div style="margin-top: 10px;"><strong>${scoreLabel}:</strong> ${result.score_percent}%</div>
            <div style="margin-top: 10px;"><strong>${correctLabel}:</strong> ${result.correct_answer}</div>
        `;

        goldenArea.innerHTML = `<strong>${lang === 'ro' ? 'Explicație' : 'Explanation'}:</strong><br>${result.golden_explanation}`;

        resultArea.classList.remove('hidden');
    }
};
