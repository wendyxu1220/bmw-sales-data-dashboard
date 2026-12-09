'''
Project: MP5
Student: Wendy Xu
'''

# Add additional imports if needed

import io
import re
import time
import math
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from flask import Flask, request, jsonify, make_response

# Data source:
# https://www.kaggle.com/datasets/junaid512/bmw-car-sales-classification-dataset

app = Flask(__name__)
df = pd.read_csv("main.csv")

home_visits = 0
donate_clicks = {"A": 0, "B": 0}
last_requests = {}
visitors = []
subscribers = 0


@app.route("/")
def home():
    global home_visits

    with open("index.html", encoding="utf-8") as f:
        html = f.read()

    if home_visits < 10:
        version = "A" if home_visits % 2 == 0 else "B"
    else:
        version = "A" if donate_clicks["A"] >= donate_clicks["B"] else "B"

    home_visits += 1

    if version == "A":
        html = html.replace("DONATE_LINK", "donate.html?from=A")
        html = html.replace("DONATE_TEXT", "Support Our Project")
    else:
        html = html.replace("DONATE_LINK", "donate.html?from=B")
        html = html.replace("DONATE_TEXT", "Help Keep This Data Free")

    return html


@app.route("/browse.html")
def browse():
    table = df.to_html(index=False, float_format=lambda x: str(x))
    return (
        "<html><body><h1>BMW Sales Data</h1>"
        '<a href="/">Home</a>'
        + table +
        "</body></html>"
    )


@app.route("/browse.json")
def browse_json():
    ip = request.remote_addr
    now = time.time()

    if ip not in visitors:
        visitors.append(ip)

    if ip in last_requests:
        elapsed = now - last_requests[ip]
        if elapsed < 60:
            response = make_response("Too Many Requests", 429)
            response.headers["Retry-After"] = str(math.ceil(60 - elapsed))
            return response

    last_requests[ip] = now
    return jsonify(df.to_dict(orient="records"))


@app.route("/visitors.json")
def visitor_list():
    return jsonify(visitors)


@app.route("/donate.html")
def donate():
    version = request.args.get("from")
    if version in donate_clicks:
        donate_clicks[version] += 1

    with open("donate.html", encoding="utf-8") as f:
        return f.read()


@app.route("/email", methods=["POST"])
def email():
    global subscribers

    address = request.data.decode("utf-8")
    pattern = r"[A-Za-z0-9]+@[A-Za-z0-9]+\.[A-Za-z]{3}"

    if re.fullmatch(pattern, address):
        with open("emails.txt", "a") as f:
            f.write(address + "\n")
        subscribers += 1
        return jsonify(
            f"Thanks, your subscriber number is {subscribers}!"
        )

    return jsonify("Invalid email! Please enter a valid address.")


def svg_response(fig):
    output = io.BytesIO()
    fig.savefig(output, format="svg", bbox_inches="tight")
    plt.close(fig)

    response = make_response(output.getvalue())
    response.headers["Content-Type"] = "image/svg+xml"
    return response


@app.route("/dashboard1.svg")
def dashboard1():
    bins = request.args.get("bins", default=10, type=int)
    bins = max(1, min(bins, 100))

    fig, ax = plt.subplots()
    ax.hist(df["Price_USD"].dropna(), bins=bins,
            color="steelblue", edgecolor="white")
    ax.set_xlabel("Price (USD)")
    ax.set_ylabel("Number of Records")
    ax.set_title("BMW Price Distribution")
    return svg_response(fig)


@app.route("/dashboard2.svg")
def dashboard2():
    sales = df.groupby("Model")["Sales_Volume"].sum()
    sales = sales.sort_values(ascending=False).head(10)

    fig, ax = plt.subplots()
    ax.bar(sales.index, sales.values, color="royalblue")
    ax.set_xlabel("BMW Model")
    ax.set_ylabel("Total Sales Volume")
    ax.set_title("Top BMW Models by Sales Volume")
    ax.tick_params(axis="x", rotation=45)
    return svg_response(fig)


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True, threaded=False)
