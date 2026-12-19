from flask import Flask, render_template, jsonify, request
import random

app = Flask(__name__)

EMOJIS = ["🐶", "🦊", "🐼", "🦁", "🐸", "🐙", "🦄", "🐝",
          "🦋", "🐢", "🐧", "🦉", "🐬", "🦀", "🐞", "🦜"]

# pairs needed for each difficulty level
LEVELS = {"easy": 6, "medium": 8, "hard": 12}


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/new-game/<level>")
def new_game(level):
    pairs = LEVELS.get(level, 8)
    chosen = random.sample(EMOJIS, pairs)
    cards = chosen * 2
    random.shuffle(cards)
    return jsonify({"cards": cards, "pairs": pairs})


# simple in-memory best scores (resets when the server restarts)
best_scores = {}


@app.route("/best-score/<level>", methods=["GET", "POST"])
def best_score(level):
    if request.method == "POST":
        data = request.get_json()
        moves = int(data.get("moves", 0))
        current = best_scores.get(level)
        if current is None or moves < current:
            best_scores[level] = moves
    return jsonify({"best": best_scores.get(level)})


if __name__ == "__main__":
    app.run(debug=True)