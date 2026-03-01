# AI-Driven Debt Recovery & Persona Analytics 🚀

### 🏆 TVS Credit E.P.I.C 7.0 Analytics Challenge Solution
This project focuses on optimizing loan collection processes by combining **Machine Learning classification** with **Generative AI**. Instead of a "one-size-fits-all" approach, this system categorizes borrowers based on repayment behavior and adjusts communication styles dynamically to maximize recovery rates.

## 🧠 The Problem
Standard debt collection is often rigid, leading to poor customer experience or missed recovery opportunities. Different borrowers require different approaches:
* **Struggling borrowers** need empathy and payment plans.
* **Strategic defaulters** need firm, assertive legal reminders.
* **Silent defaulters** need direct, clear calls to action.

## 🛠️ Technical Architecture
The solution is built on a two-tier "Brain" architecture:

### 1. The Analytical Brain (XGBoost Classifier)
* Processes customer features such as `LoanAmount`, `DelaysDays`, and historical `SentimentScore`.
* Utilizes an **XGBoost model** to classify users into 4 distinct personas.
* Outputs a `final_persona_data.csv` which acts as the intelligence layer for the chatbot.

### 2. The Conversational Brain (Gemini 1.5 Flash + Flask)
* A **Flask backend** maps the ML-predicted persona to a specific "System Prompt."
* Integrates **Google Gemini 1.5 Flash** to generate real-time, context-aware responses.
* The UI dynamically changes the **visual tone** (color-coded messages) and **conversational style** (Empathetic vs. Assertive) based on the user's risk profile.

## 🚀 Key Features
- **Behavioral Profiling:** Real-time persona identification via CustomerID.
- **Dynamic Prompt Engineering:** Injects persona-specific instructions into the LLM at runtime.
- **Sentiment-Aware UI:** The chat interface adjusts its theme based on the urgency of the collection status.
- **Automated Negotiation:** Offers partial payment plans or agent escalations depending on the user's "Cooperative" score.

## 💻 Tech Stack
- **Languages:** Python, JavaScript, HTML/CSS
- **ML Frameworks:** XGBoost, Scikit-learn, Pandas
- **AI Models:** Google Gemini 1.5 Flash API
- **Web Framework:** Flask

## 📂 Project Structure
- `notebook/`: Data preprocessing and XGBoost model training.
- `app.py`: Flask server and Gemini API integration.
- `templates/`: Interactive Chat UI.
- `data/`: Processed persona datasets.