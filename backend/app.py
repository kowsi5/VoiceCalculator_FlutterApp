from flask import Flask, request, jsonify
from calculator import calculate

app = Flask(__name__)

@app.route("/api", methods=["GET", "POST"])
def api():
    try:

        if request.method == "POST":
            data = request.get_json()
            text = data.get("text", "").strip() if data else ""
        else:
            text = request.args.get("text", "").strip()

        if not text:
            return jsonify({"error": "No 'text' parameter provided"}), 400

        # Call calculator logic
        answer = calculate(text)
        return jsonify({"answer": answer})

    except Exception as e:
        return jsonify({"error": str(e)}), 500



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
