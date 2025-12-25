# <img src="assets/Datronyxlogo.png" align="left" height="45" style="margin-right: 15px;"> Datronyx CTO Sprint: E-Commerce Churn Prediction

Welcome to the **Datronyx CTO Sprint Phase**. This project evaluates the ability to translate raw data into a **production-ready AI microservice** while adhering to the Datronyx Standard Operating Procedure (SOP).

As a **CTO Co-Founder** candidate, the focus of this repository is on business-aligned ML decisions, scalable architecture, and professional developer handoff.

---

## 📌 Problem Statement
Datronyx provides high-value predictive analytics for e-commerce partners. The objective of this sprint is to **identify customers at risk of churn** (defined by `subscription_status`) so businesses can apply proactive retention strategies.

**The Mission:** Build a microservice that:
1. Ingests customer data.
2. Returns a **churn probability**.
3. Returns a **binary churn classification**.

---

## 📈 Primary Metric: $F_2$-Score
In churn prediction, the **cost of a False Negative** (missing a customer who actually leaves) is significantly higher than a False Positive. We prioritize **Recall** over Precision.

The optimization target is the **$F_{\beta}$-Score** where $\beta = 2$:

$$F_{\beta} = (1 + \beta^2) \cdot \frac{\text{precision} \cdot \text{recall}}{(\beta^2 \cdot \text{precision}) + \text{recall}}$$

### ✅ Success Criteria
* **Performance:** $F_2$-Score $> 0.75$ on the test set.
* **Delivery:** A functional, Dockerized, and documented API endpoint.

---

## 🛠 Tech Stack & Environment
| Component | Technology |
| :--- | :--- |
| **Language** | Python 3.9+ |
| **Framework** | FastAPI (Preferred) |
| **Containerization** | Docker |
| **Version Control** | GitHub (Feature Branch Workflow) |
| **Documentation** | Swagger / OpenAPI |

---

## 📂 Project Structure
```text
.
├── data/
│   └── ecommerce_churn_2025.csv    # Raw dataset
├── research/
│   └── eda.ipynb                   # Exploratory Data Analysis & Insights
├── models/
│   └── churn_model.pkl             # Serialized model artifact
├── main.py                         # FastAPI application entry point
├── requirements.txt                # Project dependencies
├── Dockerfile                      # Containerization instructions
└── README.md                       # Project documentation
```

---

## 🚀 Local Setup

```bash
# Clone repository
git clone <repository-url>
cd <repository-name>

# Create feature branch
git checkout -b feat/cto-sprint-[your-name]

# Install dependencies
pip install -r requirements.txt

```
- **Raw Data is located at:** data/ecommerce_churn_2025.csv

# 📋 Datronyx CTO Sprint Tasks (SOP Steps 7–11)

This document outlines the **mandatory sprint tasks** for the Datronyx CTO Sprint.  
The objective is to evaluate your ability to move from **data discovery** to **production-ready delivery**, while aligning technical decisions with business goals.

You are expected to follow **Datronyx Standard Operating Procedure (SOP)** strictly.

---

## Phase 1: Discovery & Exploratory Data Analysis  

### Objective
Understand customer behavior patterns and identify signals that contribute to churn.

### Required Analysis
- Analyze the relationship between:
  - `cancellations_count`
  - `purchase_frequency`
  - `subscription_status`
- Perform statistical and visual exploration to justify feature relevance.
- Handle categorical encoding for:
  - `country`
  - `preferred_category`

### Deliverable
- A **Jupyter Notebook** placed in the `/research` folder
- Notebook must include:
  - Clear visualizations
  - Observations and insights
  - Feature engineering decisions

---

## 🤖 Phase 2: Model Training  

### Objective
Build a churn prediction model optimized for **Recall**, not raw accuracy.

### Requirements
- Train a classification model such as:
  - Random Forest
  - XGBoost
  - Gradient Boosting (or equivalent)
- Predict the target variable:
  - `subscription_status`
- Optimize primarily for **F₂-Score**
- Perform proper train/validation/test splitting

### Deliverable
- Final trained model saved as:
  - `.pkl` or `.joblib`
- Model artifact must be stored in the `/models` directory

---

## 🌐 Phase 3: API Wrapper  

### Objective
Expose the trained model as a **production-ready inference API**.

### Requirements
- Implement a `POST /predict` endpoint in `main.py`
- Endpoint must:
  - Accept a JSON payload representing a customer record
  - Perform preprocessing
  - Return:
    - Churn probability
    - Binary churn prediction

### Example Output
```json
{
  "churn_probability": 0.81,
  "churn_prediction": 1
}
```
---

## ⚙️ Phase 4: Deployment Preparation

### Docker Requirements

- Application runs fully inside a Docker container
- Listens on **port 8000**
- Loads the trained model **at startup**
- Stateless and API-driven

---

### 🐳 Dockerfile (Finalized)

The provided `Dockerfile` ensures:
- Lightweight Python base image
- Deterministic dependency installation
- Fast startup for inference workloads

---

### Docker Commands

#### Build the Image and run the Container
```bash
docker build -t datronyx-churn-api .

docker run -p 8000:8000 datronyx-churn-api
```

## Phase 5: Developer Handoff & Documentation
  - Ensure the API is fully documented via Swagger/OpenAPI (accessible at /docs).
  - Prepare a Project Closure Report.

## Submission Instructions:
- Push Your Branch: 
```bash
git push origin feat/cto-sprint-[your-name]
```
- Open a Pull request(PR):
    - Target: Main branch

### Project Closure Report
- Performance Summary: Your final $F_2$-score and a brief note on feature importance.
- Architectural Choices: Why did you choose this specific model/structure?
- Scalability Note: How would you adapt this for 1,000,000+ records?
- Maintenance: Suggestions for a retraining schedule or monitoring.

### Evaluation Criteria:
- **Strategic Thinking**: Did you optimize for the business goal (Recall) or just raw accuracy?
- **Code Cleanliness**: Is your code modular, readable, and following PEP8?
- **SOP Adherence**: Did you follow the steps from Discovery to Handoff?
- **Vibe Check**: How clear and professional is your communication in the PR and documentation?



