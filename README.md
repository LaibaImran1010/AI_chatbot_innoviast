# 🎓 Superior University Student Helpdesk Bot

An intelligent, web-based conversational interface built to streamline student support services. This application acts as a virtual academic counselor to handle routine campus inquiries efficiently while employing strict security guardrails.

Developed during the **InnoViast AI Development Internship**.

---

## 👤 Developer Profile
* **Name:** Laiba Imran
* **Affiliation:** InnoViast AI Development Internship

---

## 📝 Project Overview
The primary objective of this project is to provide students with instant, 24/7 access to critical university policies, operational details, and academic frameworks. By simulating a localized knowledge base, the application eliminates administrative bottlenecks at the registrar and accounts desks during peak enrollment weeks.

### ⚙️ Core Features
* **Comprehensive Campus Knowledge Base:** Maps detailed institutional data including course registration steps, grading criteria, hostel details, and IT/LMS support.
* **Academic Framework Support:** Fully documents specialized campus pathways such as the unique **3U1M Program Framework** (3 Years Academic Grounding + 1 Year Market Experience).
* **Deterministic Guardrail Engine:** Instantly screens and filters out-of-scope or irrelevant queries (e.g., programming requests, recipes, weather updates, or sports trivia).
* **Persistent Session Memory:** Implements Streamlit's session state structure to preserve chat conversations cleanly during active browser interactions.

---

## 🛠️ Tech Stack
* **Language:** Python 3.x
* **Frontend Web Framework:** Streamlit
* **IDE:** Visual Studio Code
* **Operating System:** Windows

---

## 🛑 Security Guardrails & Fallback System
To maintain absolute domain alignment, the helpdesk rejects all non-university topics. If a user tries to bypass the system with irrelevant prompts or typos (e.g., *"hows the wether today"*), the application intercepts it and outputs a structured boundary error:

> ⚠️ **System Boundary Response:** `⚠️ This question is irrelevant to the subject matter of this helpdesk. Please ask an official university or campus-related question.`

---

## 🚀 How to Run the Project Locally

Follow these steps to set up and run the chatbot application on your system:

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git)
cd YOUR_REPOSITORY_NAME
