
# LinkedIn-post-ideation-agent

## Run locally

1. Add your Groq API key to `backend/.env`:

   ```env
   GROQ_API_KEY=your_api_key
   ```

2. Install the backend dependencies (`flask`, `groq`, and `python-dotenv`) if needed.
3. Start the app from the `backend` folder:

   ```powershell
   cd backend
   python app.py
   ```

4. Open [http://127.0.0.1:5000](http://127.0.0.1:5000). Flask serves the frontend and API from the same origin. If you use VS Code Live Server on port 5500, keep Flask running too; the frontend connects to it automatically.

Generated ideas can be downloaded as `ideas.txt` or `ideas.json` from the page.