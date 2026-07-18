import os
from google import genai
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn
from typing import List

# AI कॉन्फिगरेशन (Render च्या तिजोरीतून Key घेईल)
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", "YOUR_API_KEY_HERE")
client = genai.Client(api_key=GOOGLE_API_KEY)

app = FastAPI(title="P.A.N.T.H.E.R. Core Grid")

# ----------------- Data Models -----------------
class CommandRequest(BaseModel):
    command: str
    mode: str = "jarvis"  

class CrashReport(BaseModel):
    app_name: str
    error_message: str
    stack_trace: str

# मेमरी: आलेले क्रॅश आणि AI चे फिक्स सेव्ह करण्यासाठी
crash_logs = []

# ----------------- HTML & CSS (The UI Dashboard) -----------------
html_content = """
<!DOCTYPE html>
<html lang="mr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>P.A.N.T.H.E.R. OS - Boss Mode</title>
    <style>
        body {
            background-color: #0a0f16;
            background-image: radial-gradient(circle at 50% 0%, #1a2a40, #0a0f16);
            color: #00ffcc;
            font-family: 'Courier New', Courier, monospace;
            text-align: center;
            padding: 20px;
            margin: 0;
            min-height: 100vh;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .container {
            background: rgba(16, 25, 40, 0.6);
            padding: 25px;
            border-radius: 20px;
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border: 1px solid rgba(0, 255, 204, 0.3);
            box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
            width: 100%;
            max-width: 450px;
        }
        h2 { margin-top: 0; text-shadow: 0 0 10px #00ffcc; }
        select, input, button {
            width: 100%; padding: 12px; margin: 8px 0; border-radius: 8px;
            border: 1px solid #00ffcc; background: #0d1117; color: #00ffcc;
            font-size: 16px; box-sizing: border-box; outline: none;
        }
        select:focus, input:focus { box-shadow: 0 0 15px rgba(0, 255, 204, 0.5); }
        
        .btn-primary { background: #00ffcc; color: #000; font-weight: bold; cursor: pointer; transition: 0.3s; }
        .btn-primary:active { transform: scale(0.95); }
        
        .btn-alert { background: transparent; color: #ff4d4d; border: 1px solid #ff4d4d; font-weight: bold; cursor: pointer; }
        .btn-alert:hover { background: rgba(255, 77, 77, 0.2); }
        
        .btn-test { background: transparent; color: #ffaa00; border: 1px dashed #ffaa00; font-size: 14px; cursor: pointer; }

        #output {
            text-align: left; margin-top: 20px; padding: 15px; background: rgba(0, 0, 0, 0.5);
            border: 1px solid #00ffcc; min-height: 150px; border-radius: 8px;
            white-space: pre-wrap; font-size: 14px; line-height: 1.5; color: #e6f1ff;
            overflow-y: auto; max-height: 400px;
        }
        .crash-box { border: 1px solid #ff4d4d; padding: 10px; margin-top: 10px; background: rgba(255, 0, 0, 0.1); border-radius: 5px;}
        .crash-title { color: #ff4d4d; font-weight: bold; font-size: 16px; margin-bottom: 5px; }
    </style>
</head>
<body>
    <div class="container">
        <h2>🐾 P.A.N.T.H.E.R. OS</h2>
        
        <!-- Regular Command Section -->
        <select id="mode">
            <option value="jarvis">⚙️ जार्व्हिस (Coder & Security)</option>
            <option value="lawyer">⚖️ कट्टा मोड (Smart Lawyer)</option>
            <option value="general">🧠 जनरल ॲसिस्टंट</option>
        </select>
        <input type="text" id="cmd" placeholder="कमांड दे भावा...">
        <button class="btn-primary" onclick="sendCommand()">Send Command ⚡</button>
        
        <hr style="border-color: rgba(0,255,204,0.2); margin: 20px 0;">
        
        <!-- Server Monitoring Section -->
        <button class="btn-alert" onclick="checkAlerts()">🚨 सिस्टीम अलर्ट (Crash Logs)</button>
        <button class="btn-test" onclick="simulateCrash()">🐛 Simulate App Crash (Test)</button>

        <div id="output">सिस्टीम रेडी आहे. कमांड किंवा अलर्टची वाट बघतोय...</div>
    </div>

    <script>
        const out = document.getElementById('output');

        // नॉर्मल कमांड फंक्शन
        async function sendCommand() {
            const cmd = document.getElementById('cmd').value;
            const mode = document.getElementById('mode').value;
            if(!cmd) { out.innerHTML = "⚠️ भावा, आधी काहीतरी कमांड टाक!"; return; }
            out.innerHTML = "⚡ पँथर विचार करत आहे... जरा थांब...";
            try {
                const res = await fetch('/api/execute', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ command: cmd, mode: mode })
                });
                const data = await res.json();
                out.innerHTML = data.status === 'success' ? data.response : "❌ Error: " + data.message;
            } catch(e) { out.innerHTML = "❌ Network Error!"; }
        }

        // क्रॅश अलर्ट चेक करणारं फंक्शन
        async function checkAlerts() {
            out.innerHTML = "🔍 क्रॅश लॉग स्कॅन करत आहे...";
            try {
                const res = await fetch('/api/get-crashes');
                const data = await res.json();
                
                if (data.status === 'success' && data.crashes.length > 0) {
                    let htmlStr = "<h3>🚨 लेटेस्ट क्रॅश अलर्ट्स:</h3>";
                    data.crashes.forEach((crash, index) => {
                        htmlStr += `<div class='crash-box'>
                            <div class='crash-title'>📱 App: ${crash.app}</div>
                            <div style='color: #ffaa00; margin-bottom: 5px;'><b>Error:</b> ${crash.error}</div>
                            <div style='color: #00ffcc;'><b>Panther's Fix:</b><br>${crash.fix}</div>
                        </div>`;
                    });
                    out.innerHTML = htmlStr;
                } else {
                    out.innerHTML = "✅ सर्व सिस्टीम सेफ आहेत! कोणताही क्रॅश नाही.";
                }
            } catch(e) { out.innerHTML = "❌ Error fetching alerts!"; }
        }

        // टेस्टिंगसाठी खोटा क्रॅश पाठवणारं फंक्शन
        async function simulateCrash() {
            out.innerHTML = "🐛 MahaKumbh मधून खोटा क्रॅश पाठवत आहे...";
            try {
                const res = await fetch('/api/crash-alert', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ 
                        app_name: "MahaKumbh App", 
                        error_message: "java.lang.NullPointerException: Attempt to invoke virtual method on a null object reference",
                        stack_trace: "at com.panther.mahakumbh.ProfileFragment.getUserData(ProfileFragment.kt:42)"
                    })
                });
                const data = await res.json();
                out.innerHTML = "✅ क्रॅश रिपोर्ट पँथरकडे गेला! आता 'सिस्टीम अलर्ट' बटण दाबून फिक्स चेक कर.";
            } catch(e) { out.innerHTML = "❌ Error sending crash!"; }
        }
    </script>
</body>
</html>
"""
# -----------------------------------------------------------------

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return html_content

@app.post("/api/execute")
def execute_command(req: CommandRequest):
    try:
        if req.mode == "jarvis":
            prompt = f"Tu ek world-class Senior Software Engineer ahes. User chi requirement: '{req.command}'. Best, secure code de ani Marathi madhye samjav."
        elif req.mode == "lawyer":
            prompt = f"Tu P.A.N.T.H.E.R. ahe. Ek expert Marathi Vakil. Prashna: '{req.command}'."
        else:
            prompt = f"Tu P.A.N.T.H.E.R. ahes. User ne vicharla: '{req.command}'. Marathi madhye uttar de."
            
        response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
        return {"status": "success", "mode_used": req.mode, "response": response.text}
    except Exception as e: return {"status": "error", "message": str(e)}

# --- NEW: BOSS MODE (Auto-Crash Fixer APIs) ---

# १. जेव्हा ॲप क्रॅश होईल, तेव्हा हा एंडपॉईंट डेटा घेईल (भविष्यात Firebase इथंच डेटा पाठवेल)
@app.post("/api/crash-alert")
def receive_crash_alert(report: CrashReport):
    try:
        prompt = f"""
        Tu ek Senior Android Developer ahes. 
        Maza '{report.app_name}' app crash zala ahe. 
        Error: {report.error_message}
        Stack Trace: {report.stack_trace}
        
        Krupa karun ha error ka aala te Marathi madhye samjav ani he fix karnyasathi Kotlin code de.
        """
        response = client.models.generate_content(model='gemini-2.5-flash', contents=prompt)
        
        # क्रॅश आणि AI चं सोल्युशन मेमरीमध्ये सेव्ह करणे
        crash_logs.append({
            "app": report.app_name,
            "error": report.error_message,
            "fix": response.text
        })
        
        return {"status": "success", "message": "Crash analyzed!"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

# २. डॅशबोर्डवर अलर्ट्स दाखवण्यासाठी एंडपॉईंट
@app.get("/api/get-crashes")
def get_crashes():
    return {"status": "success", "crashes": crash_logs}

if __name__ == "__main__":
    print("\n🌐 [ Panther Grid - Boss Mode ] >> सर्व्हर स्टार्ट झाला आहे...")
    uvicorn.run(app, host="0.0.0.0", port=8000)