
from flask import Flask, render_template, request, jsonify
from subnet import calculate_subnet

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    data = request.get_json(silent=True) or {}
    ip = data.get("ip", "")

    try:
        result = calculate_subnet(ip)
        return jsonify(result)

    except ValueError as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)

