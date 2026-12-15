from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from contextlib import asynccontextmanager
from api.chat.routing import router as chat_router
import os
from api.db import init_db

@asynccontextmanager
async def lifespan(app:FastAPI):
    init_db()
    yield
    

app=FastAPI(lifespan=lifespan)
app.include_router(chat_router,prefix="/api/chats")
MY_PROJECT=os.environ.get("MY_API_KEY")

@app.get('/', response_class=HTMLResponse)
def read_index():
  return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI Email Agent API</title>
        <style>
            * { box-sizing: border-box; margin: 0; padding: 0; }
            body {
                font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
                background: #0f172a;
                color: #f8fafc;
                display: flex;
                justify-content: center;
                align-items: center;
                min-height: 100vh;
                padding: 20px;
            }
            .card {
                background: #1e293b;
                border: 1px solid #334155;
                border-radius: 16px;
                max-width: 600px;
                width: 100%;
                padding: 32px;
                box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3);
            }
            .badge {
                display: inline-block;
                background: rgba(56, 189, 248, 0.15);
                color: #38bdf8;
                font-size: 12px;
                font-weight: 600;
                padding: 4px 10px;
                border-radius: 999px;
                margin-bottom: 16px;
            }
            h1 { font-size: 24px; margin-bottom: 12px; }
            p { color: #94a3b8; line-height: 1.6; margin-bottom: 20px; font-size: 15px; }
            .endpoint-box {
                background: #0f172a;
                border: 1px solid #334155;
                border-radius: 8px;
                padding: 12px 16px;
                font-family: monospace;
                font-size: 13px;
                color: #e2e8f0;
                margin-bottom: 20px;
                word-break: break-all;
            }
            .method {
                color: #4ade80;
                font-weight: bold;
                margin-right: 8px;
            }
            textarea {
                width: 100%;
                background: #0f172a;
                border: 1px solid #334155;
                border-radius: 8px;
                color: #f8fafc;
                padding: 12px;
                font-size: 14px;
                resize: vertical;
                min-height: 90px;
                margin-bottom: 12px;
            }
            textarea:focus { outline: none; border-color: #38bdf8; }
            .actions { display: flex; gap: 12px; align-items: center; }
            button {
                background: #38bdf8;
                color: #0f172a;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                font-weight: 600;
                font-size: 14px;
                cursor: pointer;
                transition: background 0.2s;
            }
            button:hover { background: #7dd3fc; }
            button:disabled { opacity: 0.6; cursor: not-allowed; }
            a.docs-link {
                color: #94a3b8;
                font-size: 14px;
                text-decoration: none;
                margin-left: auto;
            }
            a.docs-link:hover { color: #f8fafc; text-decoration: underline; }
            #status {
                margin-top: 16px;
                font-size: 14px;
                padding: 12px;
                border-radius: 8px;
                display: none;
            }
            .success { background: rgba(74, 222, 128, 0.15); color: #4ade80; display: block !important; }
            .error { background: rgba(248, 113, 113, 0.15); color: #f87171; display: block !important; }
        </style>
    </head>
    <body>
        <div class="card">
            <span class="badge">AI Agent Online</span>
            <h1>AI Email Research Assistant</h1>
            <p>
                Send a <strong>POST</strong> request to the endpoint below with a message in the JSON body, 
                and the agent will research your request and send the response directly to your email inbox.
            </p>

            <div class="endpoint-box">
                <span class="method">POST</span>/api/chats/
            </div>

            <textarea id="messageInput" placeholder="e.g., Research why it is good to go outside and email me the results..."></textarea>
                
            <div class="actions">
                <button id="sendBtn" onclick="sendMessage()">Send Request</button>
                <a href="/docs" class="docs-link">Open API Docs &rarr;</a>
            </div>

            <div id="status"></div>
        </div>

        <script>
            async function sendMessage() {
                const input = document.getElementById("messageInput");
                const btn = document.getElementById("sendBtn");
                const status = document.getElementById("status");
                const message = input.value.trim();

                if (!message) return;

                btn.disabled = true;
                btn.textContent = "Processing...";
                status.className = "";
                status.style.display = "none";

                try {
                    const res = await fetch("/api/chats/", {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({ message })
                    });
                    const data = await res.json();

                    if (res.ok) {
                        status.className = "success";
                        status.textContent = data.content || "Done! Check your email inbox.";
                        input.value = "";
                    } else {
                        status.className = "error";
                        status.textContent = "Error: " + (data.detail || "Something went wrong.");
                    }
                } catch (err) {
                    status.className = "error";
                    status.textContent = "Network error: " + err.message;
                } finally {
                    btn.disabled = false;
                    btn.textContent = "Send Request";
                }
            }
        </script>
    </body>
    </html>
    """