# Agent-to-Agent Educational Planning Assistant  
### LangGraph + Gemini 2.5 Flash Implementation

---

## 📌 Overview

This project implements a minimal yet functional **Agent-to-Agent (A2A) collaboration pattern** inside a domain-specific conversational AI assistant.

The assistant helps students plan next steps toward a career goal (e.g., becoming a Machine Learning Engineer) using multiple specialized agents that communicate through structured shared state.

The system is built using:

- **Python 3.12**
- **LangGraph** (for agent orchestration)
- **Google Gemini 2.5 Flash** (LLM)
- **Pydantic** (typed shared state validation)

The focus is on demonstrating structured A2A communication and clear agent responsibility separation.

---

## 🏗 Architecture

The system follows a **Supervisor (Coordinator) Pattern** using LangGraph.

### Agents

### 1️⃣ Coordinator Agent
- Orchestrates workflow
- Consolidates final response
- Supervises overall state transition

### 2️⃣ Domain Reasoning Agent
- Interprets user career goal
- Extracts required skills
- Identifies important considerations
- Produces structured JSON output

### 3️⃣ Recommendation Agent
- Consumes structured domain analysis
- Generates actionable roadmap
- Produces structured JSON recommendations

---

## 🔄 Agent-to-Agent Communication Model

Agents communicate via a shared typed state object:

```python
AgentState
Each agent:

Reads structured data from state

Produces validated structured outputs

Passes enriched state to downstream agents

User Query
    ↓
Domain Agent
    ↓
Recommendation Agent
    ↓
Coordinator Agent
    ↓
Final Assistant Response
```
📦 Tech Stack

-Python 3.12

-LangGraph

-google-genai (Gemini 2.5 Flash)

-Pydantic

-python-dotenv

⚙️ Setup Instructions
1️⃣ Clone Repository
```
git clone https://github.com/YOUR_USERNAME/a2a-educational-assistant.git
cd a2a-educational-assistant
```
2️⃣ Create Virtual Environment
```
python -m venv venv
venv\Scripts\activate
```
3️⃣ Install Dependencies
```
pip install -r requirements.txt
```
4️⃣ Add Gemini API Key

Create a .env file in project root:
```
GEMINI_API_KEY=your_api_key_here
```
You can generate an API key from:
https://aistudio.google.com/

5️⃣ Run the Assistant
```
python main.py
```

## 🧠 Design Decisions

- **Supervisor Pattern** for orchestration clarity  
- **Structured JSON outputs** for agent interoperability  
- **Pydantic validation** to enforce schema integrity  
- **LLM abstraction layer (`llm.py`)** for modularity  
- **JSON extraction fallback** to handle imperfect LLM outputs  
- **Explicit state transitions using LangGraph**

---

## ⚖️ Trade-offs

- Sequential flow (no dynamic routing for simplicity)

- No persistent memory (scope intentionally limited)

- No frontend (focus on core A2A logic)


## 🚀 Possible Future Improvements

- Add conversational memory  
- Add dynamic routing agent  
- Add constraint modeling (budget, timeline)  
- Deploy via FastAPI or Streamlit UI  
- Add evaluation metrics


---

## 🧪 Example Run

### Input

```bash
python main.py "I want to become a Machine Learning Engineer"
```


Output (Sample)
```
===== FINAL ASSISTANT RESPONSE =====

🎯 Career Goal:
To design, develop, deploy, and maintain machine learning models and systems in production environments, integrating them into larger software systems and solving real-world problems using data-driven insights.

📚 Required Skills:
Python Programming (advanced), Mathematics & Statistics (Linear Algebra, Calculus, Probability), Machine Learning Algorithms, Data Structures & Algorithms, ML Frameworks (TensorFlow, PyTorch), SQL, Cloud Platforms, Software Engineering Principles, MLOps Concepts.

⚠ Considerations:
Building a strong project portfolio, Continuous learning, Gaining internship experience, Understanding ML vs Data Science roles, Developing communication and collaboration skills.

🚀 Roadmap:
- Master advanced Python programming and OOP.
- Build a strong mathematical foundation.
- Learn core ML algorithms and evaluation methods.
- Gain hands-on experience with TensorFlow/PyTorch.
- Build and deploy end-to-end ML projects.
- Learn cloud deployment and MLOps practices.

🛠 Suggested Projects:
- Deploy a predictive ML model as a REST API.
- Build a recommendation system with scalable backend.
- Create an automated MLOps pipeline.
- Deploy a deep learning model using TensorFlow or PyTorch.

💡 Additional Advice:
Focus on building a strong GitHub portfolio and gaining real-world experience through internships and projects.
```
Main.py with question

<img width="1919" height="1019" alt="image" src="https://github.com/user-attachments/assets/659185c0-bf67-4944-a097-4ff33143c4b1" />

Response


<img width="1919" height="1024" alt="image" src="https://github.com/user-attachments/assets/e06c123b-5cd3-4844-8f44-9451460209ec" />
