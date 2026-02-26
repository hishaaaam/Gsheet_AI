# ⚡ Nexus Sheets AI

**Nexus Sheets AI** is a full-stack automation platform that lets you control Google Sheets through both **instant manual operations** and an **AI-powered natural language assistant**.

Built for performance, clarity, and real-world automation workflows.

---

## 🚀 Features

### ⚡ Manual Mode (Ultra Fast)

* Write / update any cell
* Delete rows
* View live sheet data
* Direct FastAPI → Google Sheets pipeline
* No AI latency

### 🤖 AI Mode (Smart Automation)

* Natural language commands
* Powered by **Ollama (phi3:mini)**
* Converts prompts → sheet actions
* Chat-based interface

### 🎨 Premium UI

* Neon cyber interface
* Interactive particle background
* Glassmorphism cards
* Two-page architecture (Home + Editor)
* Enterprise dashboard feel

---

## 🧠 Architecture

### Manual Path (Fast)

```
Streamlit UI → FastAPI → Google Sheets API
```

### AI Path (Intelligent)

```
Streamlit UI → FastAPI → Ollama (phi3:mini) → Google Sheets
```

This hybrid design ensures both **speed** and **intelligence**.

---

## 🛠 Tech Stack

* **Frontend:** Streamlit
* **Backend:** FastAPI
* **LLM Runtime:** Ollama
* **Model:** phi3:mini
* **Data Layer:** Google Sheets API
* **Language:** Python 3.10+

---

## 📁 Project Structure

```
simple-gsheet-ai/
│
├── app.py
├── sheets_service.py
├── llm_agent.py
├── streamlit_app.py
├── requirements.txt
└── service_account.json   (NOT INCLUDED)
```

⚠️ **Important:**
The `service_account.json` file is intentionally excluded for security.

---

## 🔐 Google Sheets Setup (Required)

Follow these steps carefully.

### 1️⃣ Create Google Cloud Project

* Go to Google Cloud Console
* Create a new project
* Enable:

  * Google Sheets API
  * Google Drive API (recommended)

---

### 2️⃣ Create Service Account

* APIs & Services → Credentials
* Create → Service Account
* Generate JSON key

You will download:

```
service_account.json
```

👉 Place this file in the project root.

---

### 3️⃣ Share Your Google Sheet

Open your sheet → **Share** → add the service account email:

```
xxxx@xxxx.iam.gserviceaccount.com
```

Give **Editor** access.

✅ If you skip this, writes will fail.

---

## 🤖 Ollama Setup (phi3:mini)

This project uses a **local open-source LLM** via Ollama.

### Install Ollama

Download from:

👉 https://ollama.com

---

### Pull the model

```bash
ollama pull phi3:mini
```

---

### Run the model

```bash
ollama run phi3:mini
```

Keep Ollama running in the background.

---

## 🧪 Installation

### 1️⃣ Clone repo

```bash
git clone https://github.com/your-username/nexus-sheets-ai.git
cd nexus-sheets-ai
```

---

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Add your service account

Place your downloaded file as:

```
service_account.json
```

in the project root.

---

## ▶️ Running the Project

### Terminal 1 — Start FastAPI

```bash
uvicorn app:app --reload
```

---

### Terminal 2 — Start Streamlit UI

```bash
streamlit run streamlit_app.py
```

---

## 🧪 Example AI Commands

Try in the AI assistant:

* `write John in A2`
* `write 5000 in B5`
* `summarize the sheet`
* `update A1 to Completed`

---

## ⚡ Performance Notes

* Manual operations are **near-instant**
* AI operations depend on local model speed
* `phi3:mini` is optimized for:

  * low latency
  * low memory
  * local execution

---

## 🔒 Security Notes

* ❌ `service_account.json` is NOT included
* ❌ Never commit credentials
* ✅ Add it locally only
* ✅ Share sheet with service account

---

## 🚧 Future Improvements

* Floating AI modal
* Excel-like grid editor
* Bulk CSV upload
* Multi-sheet support
* Streaming AI responses
* SaaS deployment

---

## 👨‍💻 Author

**Hisham Hidayathulla**

Built as a high-performance AI + automation workflow system.

---

## ⭐ If you like this project

Give it a star ⭐ and consider contributing!

---

**Nexus Sheets AI — Where Speed Meets Intelligence.**
