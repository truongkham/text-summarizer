from flask import Flask, render_template, request, jsonify
from summarizer import summarize_text

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    data = request.get_json()
    text = data.get('text', '').strip()
    max_length = int(data.get('max_length', 150))
    min_length = int(data.get('min_length', 40))

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    summary = summarize_text(text, max_length, min_length)
    
    original_words = len(text.split())
    summary_words = len(summary.split())
    reduction = round((1 - summary_words / original_words) * 100, 1)

    return jsonify({
        'summary': summary,
        'original_words': original_words,
        'summary_words': summary_words,
        'reduction': reduction
    })

if __name__ == '__main__':
    app.run(debug=True)