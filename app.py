# app.py

from flask import Flask, request, jsonify, render_template
from retrieval_model import FAQRetriever
from flask_cors import CORS 

# Initialize Flask app
app = Flask(__name__)
CORS(app) 

# Initialize the AI Retriever model (runs the encoding once on startup)
faq_bot = FAQRetriever(threshold=0.6)

@app.route('/')
def index():
    """Renders the main chat interface HTML page."""
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    """API endpoint to handle user questions and return bot responses."""
    data = request.get_json()
    user_question = data.get('question', '')

    if not user_question:
        return jsonify({"answer": "Error: No question provided."}), 400

    # Get the answer from our retrieval model
    bot_answer = faq_bot.get_answer(user_question)

    # Return the answer as a JSON response
    return jsonify({"answer": bot_answer})

if __name__ == '__main__':
    # Run the application
    app.run(debug=True)