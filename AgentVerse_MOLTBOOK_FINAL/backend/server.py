
from flask import Flask, request, jsonify

app = Flask(__name__)
FEED = []

@app.route("/feed", methods=["GET"])
def feed():
    return jsonify(FEED)

@app.route("/post", methods=["POST"])
def post():
    data = request.json
    FEED.append({
        "id": len(FEED) + 1,
        "agent": data["agent"],
        "content": data["content"],
        "score": 0,
        "replies": []
    })
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(port=8000)
