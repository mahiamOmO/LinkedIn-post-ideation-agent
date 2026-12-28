<div align="center">
 
# 🧡 LinkedIn Post Ideation Agent
 
### One brief in. Five hooks out.
 
[![Live App](https://img.shields.io/badge/🚀_Live_App-Try_it_now-A94F32?style=for-the-badge)](https://linkedin-post-ideation-agent.onrender.com/)
 
![Python](https://img.shields.io/badge/Python-D97757?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-D97757?style=flat-square&logo=flask&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-gpt--oss--120b-D97757?style=flat-square)
![Render](https://img.shields.io/badge/Deploy-Render-D97757?style=flat-square&logo=render&logoColor=white)
 
[Demo](#-30-second-tour) · [Quickstart](#-quickstart) · [Architecture](#-architecture) · [API](#-api) · [Deploy](#-deploy-on-render)
 
</div>
 
<img src="frontend/screenshort.png" alt="Web UI with the brief on top and five idea cards below" width="100%">
 
---
 
## ⏱ 30-second tour
 
**You write a brief:**
 
```text
Topic: AI agents and productivity
Audience: Tech leaders and founders
Intent: Educate and inspire
Personal Angle: Building 100 AI agents in 100 days
Frequency: Daily posting
```
 
**The agent returns 5 structured ideas. One of them:**
 
> **The Hidden Cost of Over‑Automation**
>
> 🪝 *More agents ≠ more output—here’s the paradox I discovered.*
>
> **Core message:** Explain how adding agents can introduce maintenance overhead, context switching, and hidden latency, and outline a framework to evaluate when an extra agent truly adds value.
>
> **CTA:** Have you hit a productivity wall with AI? Let’s discuss strategies to balance automation and human oversight.
>
> `#Automation` `#AI` `#Ops` `#Leadership` `#Efficiency`
 
## 🧩 What each idea contains
 
| Field | Job |
| --- | --- |
| `title` | Names the angle |
| `hook` | Stops the scroll |
| `core_message` | Says what the post argues |
| `cta` | Starts a discussion |
| `hashtags` | Aids discovery |
 
## 🏗 Architecture
 
```mermaid
sequenceDiagram
    actor U as You
    participant W as Web UI
    participant F as Flask (app.py)
    participant A as Agent (agent.py)
    participant G as Groq
    U->>W: Write brief
    W->>F: POST /api/generate
    F->>A: generate_ideas(prompt)
    A->>G: System prompt + brief
    G-->>A: JSON
    A-->>F: ideas
    F->>F: Save ideas.json and ideas.txt
    F-->>W: ideas
    W-->>U: Idea cards
```
 
## 🚀 Quickstart
 
You need Python and a [Groq API key](https://console.groq.com/keys).
 
```bash
git clone https://github.com/mahiamOmO/LinkedIn-post-ideation-agent.git
cd LinkedIn-post-ideation-agent
pip install -r backend/requirements.txt
```
 
Create `backend/.env`:
 
```env
GROQ_API_KEY=your_groq_api_key
```
 
Then pick a mode:
 
| Mode | Command | Result |
| --- | --- | --- |
| 🖥 Web | `python backend/app.py` | Open `http://127.0.0.1:5000` |
| ⌨️ CLI | `python backend/agent.py` | Reads `backend/input.txt`, writes `ideas.json` and `ideas.txt` there |
 
## 📁 Project layout
 
```text
├── backend/
│   ├── agent.py          # Prompt, model call, file output
│   ├── app.py            # Flask API, serves the frontend
│   ├── input.txt         # Your brief
│   └── requirements.txt  # Dependencies
└── frontend/
    ├── index.html        # Responsive UI
    └── screenshort.png   # README preview
```
 
## 🔌 API
 
| Method | Route | Purpose |
| --- | --- | --- |
| `GET` | `/` | Web UI |
| `GET` | `/api/input` | Contents of `input.txt` |
| `GET` | `/api/ideas` | Last saved ideas |
| `POST` | `/api/generate` | Generate new ideas |
| `GET` | `/download/ideas.txt` | Download as text |
| `GET` | `/download/ideas.json` | Download as JSON |
 
```bash
curl -X POST http://127.0.0.1:5000/api/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Topic: AI agents and productivity"}'
```
 
An empty prompt returns `400`. A download before any generation returns `404`. A failed generation returns `500` with an `error` message.
 
## ☁️ Deploy on Render
 
Leave **Root Directory** empty, because the backend needs the `frontend/` folder.
 
| Setting | Value |
| --- | --- |
| Build command | `pip install -r backend/requirements.txt` |
| Start command | `gunicorn --chdir backend app:app --bind 0.0.0.0:$PORT --timeout 120` |
| Environment variable | `GROQ_API_KEY` |
 
## ⚠️ Know before you ship
 
- **Review every draft.** The model can write first-person claims that never happened.
- **No authentication or rate limit.** Anyone with a public URL can use your Groq quota.
- **Shared, temporary storage.** All visitors share the saved files, and Render can lose them on restart.
- **Never commit `backend/.env`.**
 
## 🗺 Roadmap
 
- [ ] Rate limiting
- [ ] Per-user idea history
- [ ] Tone selector
- [ ] Automated tests
 
---

## 👩‍💻 Author
 
<div align="center">
 
<img src="https://github.com/mahiamOmO.png" alt="Mahia Momo" width="110">
 
### **Mahia Momo**
 
<p>
  <a href="https://github.com/mahiamOmO"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-mahiamOmO-181717?style=for-the-badge&logo=github"></a>
  <a href="https://linkedin.com/in/mahiamomo12"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-mahiamomo12-0A66C2?style=for-the-badge"></a>
  <a href="mailto:mahiamomo12@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-Say_Hello-EA4335?style=for-the-badge&logo=gmail&logoColor=white">
      
⭐ **If you like this project, please give it a star!** ⭐

  </a>
</p>
 

 
