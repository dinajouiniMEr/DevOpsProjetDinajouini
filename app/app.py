from flask import Flask, jsonify
app = Flask(__name__)

ABONNES = [
    {"id": 1, "nom": "Sana", "formule": "mensuelle"},
    {"id": 2, "nom": "Ali", "formule": "annuelle"},
]

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.get("/abonnes")
def abonnes():
    return jsonify(ABONNES)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
