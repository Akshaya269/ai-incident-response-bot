from flask import Flask, request
import requests
import json
import openai
import os

app = Flask(__name__)

# 🔐 Read from environment variables (SAFE)
SLACK_WEBHOOK = os.getenv("SLACK_WEBHOOK")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Set OpenAI key
openai.api_key = OPENAI_API_KEY


@app.route('/')
def home():
    return "AI Incident Bot running!"


# 🤖 AI function with fallback
def get_ai_response(summary, instance):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o-mini",
            messages=[{
                "role": "user",
                "content": f"""
You are an SRE expert.

Alert: {summary} on {instance}

Provide:
- Root causes
- Debug steps
- Fix suggestions
"""
            }]
        )

        return response['choices'][0]['message']['content']

    except Exception as e:
        print("AI Error:", e)

        return """AI unavailable (quota exceeded or API error).

Possible causes:
- High traffic
- Resource exhaustion

Steps:
- Check CPU (top)
- Check logs
- Restart service if needed
"""


# 🚨 Alert endpoint
@app.route('/alert', methods=['POST'])
def alert():
    try:
        print("===== ALERT RECEIVED =====")

        raw_data = request.data
        print("Raw Data:", raw_data)

        data = json.loads(raw_data)

        alerts = data.get('alerts', [])
        if not alerts:
            return "No alerts found", 400

        alert = alerts[0]

        summary = alert.get('annotations', {}).get('summary', 'No summary')
        instance = alert.get('labels', {}).get('instance', 'Unknown')

        # 🤖 Get AI response
        ai_response = get_ai_response(summary, instance)

        message = f"""
🚨 Alert: {summary} on {instance}

🤖 AI RCA:
{ai_response}
"""

        print("Sending to Slack...")

        # Send to Slack
        response = requests.post(SLACK_WEBHOOK, json={"text": message})

        print("Slack response:", response.status_code, response.text)

        return "Alert processed", 200

    except Exception as e:
        print("REAL ERROR:", e)
        return "Error processing alert", 500


# ▶️ Run app
if __name__ == "__main__":
    app.run(port=5000)