from flask import Flask, render_template, request, jsonify
import requests
import markdown
app = Flask(__name__)

# Global variable to store chat history
chat_log = []  # This will hold dictionaries like {"question": "...", "answer": "..."}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json.get('message')
    model = request.json.get('model', 'gemma3:1b')  # Fallback if no model provided

    # --- SYSTEM PROMPT ---
    system_prompt = (
        "# You are a helpful assistant that answers questions quickly and accurately.\n"
        "## Do NOT hallucinate—respond only with verified and known facts, even if that means taking longer.\n\n"
        "- Use clear and concise language.\n"
        "- Break different points into separate paragraphs, with TWO BLANK LINES between them.\n"
        "- Do NOT give unasked information"
        "- Respond **only** in the language the question was asked in.\n"
        "- Fully answer the question, but output a short paragraph, if not stated otherwise.\n"
        "- output each bulletpoint (if a bulltepoint is necessary) after a collon in a NEW LINE.\n"
        "- Do NOT start responses with introductions like 'Here is the answer:'—just give the answer immediately.\n\n"
    )

    # --- BUILD CHAT HISTORY PROMPT ---
    history_prompt = ""
    for pair in chat_log:
        history_prompt += f"User: {pair['question']}\nAssistant: {pair['answer']}\n\n"

    # --- FINAL COMBINED PROMPT ---
    full_prompt = system_prompt + history_prompt + f"Q: {user_input}\n"

    # --- API REQUEST TO OLLAMA ---
    response = requests.post(
        'http://localhost:11434/api/generate',
        json={
            'model': model,
            'prompt': full_prompt,
            'stream': False
        }
    )

    data = response.json()
    reply = data.get('response', 'Sorry, I didn’t understand that.')

    # --- APPEND TO CHAT LOG ---
    chat_log.append({
        "question": user_input,
        "answer": reply
    })

    html_reply = f'<div class="ai-response">{markdown.markdown(reply)}</div>'

    return jsonify({'response': html_reply})

if __name__ == '__main__':
    app.run(debug=True)