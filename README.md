# 📌 **Linkfluence Agent — Autonomous LinkedIn Content Automation**

### *An Enterprise-grade multi-agent system built using Google’s ADK*

Linkfluence Agent is an AI-powered autonomous workflow that helps creators, founders, and professionals automate their **LinkedIn content strategy, research, writing, and posting**.

This project is built for the **Kaggle Agents Intensive Capstone (Google ADK)** under the **Enterprise Agents Track**.

---

## 🚀 **What This Agent Does**

LinkfluenceAgent automates the entire LinkedIn workflow:

### **1. Onboarding (Profile Setup)**

* Collects your bio, target audience, tone, topics, and style
* Saves your profile using memory

### **2. Weekly Strategy Generation**

* Generates a 7-day content plan
* Uses a Research Agent to expand umbrella topics
* Stores the final plan persistently

### **3. Daily Content Automation**

* Automatically detects today’s real date
* Picks today’s topic & idea
* Uses Writer Agent to generate a high-quality LinkedIn post
* Sends you one preview for approval

### **4. Posting Simulation**

* Simulates posting the content
* Logs all posts for history

---

# 🧠 **Multi-Agent Architecture**

The system uses **7 coordinated agents + tools**:

### **1️⃣ Manager Agent (root)**

* Routes all user requests to the Planner agent
* Never performs work itself
* Ensures a clean orchestration pipeline

### **2️⃣ Planner Agent (brain of the system)**

* Full end-to-end autonomous workflow:

  * Load / create profile
  * Generate & expand weekly strategy
  * Request user approval
  * Generate today’s post
  * Post simulation + logging
* STRICT: uses only tool calls (no hallucinated descriptions)

### **3️⃣ Onboarding Agent**

Collects and structures user profile in strict JSON.

### **4️⃣ Strategy Agent**

Creates a 7-day content plan based on user’s niche.

### **5️⃣ Research Agent**

Expands umbrella topics into viral-quality ideas
Uses internal heuristics + FunctionTool fallback.

### **6️⃣ Writer Agent**

Writes a LinkedIn-optimized post:

* Strong hook
* Story + value
* CTA
* Tone matched to the user

### **7️⃣ Posting Agent**

Simulates posting and returns a JSON confirmation.

---

# 🗂 **Folder Structure**

```
LinkfluenceAgent/
│
├── agent.py            # Root manager agent
├── sub_agents.py       # Planner + all sub-agents
├── tools.py            # Time/Research tools (FunctionTool)
├── requirements.txt
├── README.md
├── __init__.py
└── .env  (NOT included in GitHub)
```

---

# 🧰 **Installation & Running**

### **1. Create environment**

```
python3 -m venv venv
source venv/bin/activate
```

### **2. Install dependencies**

```
pip install -r requirements.txt
```

### **3. Run ADK Web**

```
adk web
```

Then open:

```
http://localhost:8000/dev-ui?app=LinkfluenceAgent
```

---
