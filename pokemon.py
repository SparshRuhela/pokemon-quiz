from flask import Flask, request

app = Flask(__name__)

# Quiz questions
questions = [
    {"q": "Which Pokémon is Electric type?", "options": ["Pikachu", "Charmander", "Bulbasaur"], "answer": "Pikachu"},
    {"q": "Which Pokémon is Fire type?", "options": ["Squirtle", "Charmander", "Jigglypuff"], "answer": "Charmander"},
    {"q": "Which Pokémon evolves into Venusaur?", "options": ["Bulbasaur", "Pikachu", "Eevee"], "answer": "Bulbasaur"}
]

@app.route("/", methods=["GET", "POST"])
def quiz():
    score = None
    html = "<h1>Pokémon Quiz</h1><form method='POST'>"

    for i, q in enumerate(questions):
        html += f"<p>{q['q']}</p>"
        for opt in q["options"]:
            html += f"<input type='radio' name='q{i}' value='{opt}' required> {opt}<br>"

    html += "<br><button type='submit'>Submit</button></form>"

    if request.method == "POST":
        score = 0
        for i, q in enumerate(questions):
            if request.form.get(f"q{i}") == q["answer"]:
                score += 1
        html += f"<h2>Your Score: {score}/{len(questions)}</h2>"

    return html

if __name__ == "__main__":
    app.run(debug=True)
