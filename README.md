# LLM-Assisted BDD Functional Testing

This project is a functional testing prototype that leverages **Generative AI (Google Gemini)** to convert plain-English business requirements into executable **Gherkin (BDD)** test scenarios. It features a semantic validation layer to ensure AI-generated steps match existing automation code and executes tests using **Playwright**.

## 🚀 Features

* **AI-Powered Generation:** Instantly converts natural language requirements (e.g., "Login fails with wrong password") into structured `.feature` files using Google Gemini.
* **Semantic Validation:** A "Safety Shield" that parses AI output and cross-references it against a whitelist of known Python step definitions to prevent hallucinations.
* **Selective Execution:** Automatically identifies and executes only the `@happy_path` (Positive Flow) scenarios while skipping negative flows.
* **Human-in-the-Loop:** Includes a manual approval step before triggering the browser automation.

## 🛠️ Tech Stack

* **Language:** Python 3.x
* **AI Model:** Google Gemini 2.5 Flash (via `google-genai` SDK)
* **BDD Framework:** Behave
* **Browser Automation:** Playwright
* **Utilities:** Python-Dotenv (for security)

## 📂 Project Structure

```text
llm-bdd-automation/
│
├── features/
│   ├── steps/
│   │   └── web_steps.py       # Playwright step definitions (The "Robot")
│   ├── environment.py         # Browser setup and teardown hooks
│   └── generated.feature      # (Auto-generated) The Gherkin test file
│
├── llm_engine/
│   ├── __init__.py
│   └── generator.py           # Logic to interface with Google Gemini API
│
├── main.py                    # Main Orchestrator (Input -> Validate -> Execute)
├── requirements.txt           # Project dependencies
├── .env                       # API Credentials (Excluded from version control)
└── README.md                  # Project documentation
