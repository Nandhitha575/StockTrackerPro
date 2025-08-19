from flask import Flask, render_template, request, jsonify
import yfinance as yf

app = Flask(__name__)

# Route to load your frontend (index.html)
@app.route("/")
def home():
    return render_template("index.html")

# API to fetch stock/crypto price
@app.route("/get_price", methods=["GET"])
def get_price():
    symbol = request.args.get("symbol")  # stock/crypto symbol from frontend
    if not symbol:
        return jsonify({"error": "No symbol provided"}), 400

    try:
        stock = yf.Ticker(symbol)
        data = stock.history(period="1d")

        if data.empty:
            return jsonify({"error": "Invalid symbol"}), 404

        latest_price = data["Close"].iloc[-1]
        return jsonify({
            "symbol": symbol.upper(),
            "price": round(float(latest_price), 2)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__=="__main__":
    app.run(debug=True)