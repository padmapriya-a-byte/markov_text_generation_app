from flask import Flask, render_template, request
import random

app = Flask(__name__)

# Training text
text_data = """
Artificial intelligence is transforming the world.
Machine learning enables systems to learn from data.
Data science combines statistics and programming.
Artificial intelligence and machine learning are closely related.
"""

# Preprocess text
words = text_data.lower().split()

# Build Markov Chain
markov_chain = {}
for i in range(len(words) - 1):
    markov_chain.setdefault(words[i], []).append(words[i + 1])

def generate_text(start_word, length=20):
    start_word = start_word.lower()

    if start_word not in markov_chain:
        return "⚠️ The entered word is not present in the training data."

    current_word = start_word
    result = [current_word]

    for _ in range(length - 1):
        # SAFETY CHECK — stop if no next word exists
        if current_word not in markov_chain:
            break

        next_words = markov_chain.get(current_word)
        if not next_words:
            break

        current_word = random.choice(next_words)
        result.append(current_word)

    return " ".join(result)

@app.route("/", methods=["GET", "POST"])
def index():
    generated_text = None

    if request.method == "POST":
        start_word = list(request.form.values())[0]
        generated_text = generate_text(start_word)

    return render_template("index.html", generated_text=generated_text)

if __name__ == "__main__":
    app.run(debug=True)
