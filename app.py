from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

# -------------------------------
# Home Route
# -------------------------------
@app.route("/")
def home():
    return "✅ BugZero backend is running with Ollama"

# -------------------------------
# Ollama AI Function
# -------------------------------
def analyze_with_ollama(code):
    url = "http://localhost:11434/api/generate"

    payload = {
        "model": "codellama",
        "prompt": f"""
You are an expert debugging assistant.

Analyze the following code.
1. Identify bugs or issues
2. Explain the problem
3. Provide corrected code

Code:
{code}
""",
        "stream": False
    }

    response = requests.post(url, json=payload)
    return response.json()["response"]

# -------------------------------
# Analyze API
# -------------------------------
@app.route("/analyze", methods=["POST"])
def analyze_code():
    data = request.get_json()
    code = data.get("code")

    if not code:
        return jsonify({"error": "No code provided"}), 400

    result = analyze_with_ollama(code)

    return jsonify({"analysis": result})

# -------------------------------
# Simple UI
# -------------------------------
@app.route("/ui")
def ui():
    return """
    <h2>🐞 BugZero – AI Debugging Assistant</h2>
    <form id="bugForm">
        <textarea id="code" rows="12" cols="70" placeholder="Paste your code here..."></textarea><br><br>
        <button type="button" onclick="sendCode()">Analyze</button>
    </form>

    <pre id="result"></pre>

    <script>
        function sendCode() {
            const code = document.getElementById("code").value;

            fetch("/analyze", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ code: code })
            })
            .then(res => res.json())
            .then(data => {
                document.getElementById("result").innerText = data.analysis;
            });
        }
    </script>
    """

# -------------------------------
# Run Server
# -------------------------------
if __name__ == "__main__":
    app.run(debug=True)
