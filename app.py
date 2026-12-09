
from flask import Flask, render_template_string, request
import pandas as pd

from data_generator import generate_bank_data
from forecasting import forecast_cash_demand
from agent import run_cash_management_agent

app = Flask(__name__)

# Generate clearly labelled simulated data
data = generate_bank_data(365)

# Generate 7-day forecast
forecast = forecast_cash_demand(data, 7)

HTML = """
<!DOCTYPE html>
<html>
<head>
<title>Bank Cash Management AI Agent</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body {font-family:Arial;background:#f1f5f9;margin:0;color:#172554}
header {background:#102a56;color:white;padding:25px;text-align:center}
.container {max-width:1000px;margin:30px auto;padding:20px}
.card {background:white;padding:22px;border-radius:12px;
box-shadow:0 3px 12px #0001;margin-bottom:20px}
.cards {display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:15px}
.value {font-size:24px;font-weight:bold}
input,button {padding:12px;border-radius:7px;border:1px solid #cbd5e1}
button {background:#102a56;color:white;cursor:pointer}
table {width:100%;border-collapse:collapse}
td,th {padding:12px;border-bottom:1px solid #ddd;text-align:left}
footer {text-align:center;padding:20px;color:#64748b}
</style>
</head>
<body>
<header>
<h1>Bank Cash Management AI Agent</h1>
<p>Cash Demand Forecasting & Optimization Dashboard</p>
</header>

<div class="container">
<h2>Dashboard Overview</h2>

<div class="cards">
<div class="card">
<h3>Forecast Period</h3>
<div class="value">7 Days</div>
</div>
<div class="card">
<h3>Total Predicted Demand</h3>
<div class="value">Rs. {{ total }}</div>
</div>
<div class="card">
<h3>Data Source</h3>
<div class="value">SIMULATED</div>
</div>
</div>

<div class="card">
<h2>7-Day Cash Demand Forecast</h2>
<table>
<tr><th>Date</th><th>Predicted Demand (PKR)</th></tr>
{% for item in forecast %}
<tr><td>{{ item.date }}</td>
<td>Rs. {{ item.predicted_cash_demand }}</td></tr>
{% endfor %}
</table>
</div>

<div class="card">
<h2>Cash Reserve Optimization</h2>
<form method="POST">
<label>Enter available branch cash (PKR):</label><br><br>
<input type="number" name="available_cash"
min="0" step="0.01" value="{{ available }}" required>
<button type="submit">Optimize Cash</button>
</form>

{% if result %}
<h3>Optimization Results</h3>
<p>Recommended reserve: <b>Rs. {{ result.recommended_cash_reserve }}</b></p>
<p>Additional cash needed: <b>Rs. {{ result.additional_cash_needed }}</b></p>
<p>Excess cash: <b>Rs. {{ result.excess_cash }}</b></p>
{% endif %}
{% if result %}
<h3>AI Agent Recommendations</h3>
<ul>
{% for recommendation in recommendations %}
<li>{{ recommendation }}</li>
{% endfor %}
</ul>
{% endif %}
</div>

<div class="card">
<h2>AI Agent Status</h2>
<p>Data Analysis: Ready</p>
<p>Random Forest Forecasting: Ready</p>
<p>Cash Reserve Optimization: Ready</p>
<p>Data type: Simulated — not actual MCB branch transactions.</p>
</div>
</div>

<footer>BS Mathematics Final Year Project | 2026–2027</footer>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    available = 0

    if request.method == "POST":
        try:
            available = float(request.form["available_cash"])
            if available < 0:
                raise ValueError("Cash cannot be negative.")
           agent_output = run_cash_management_agent(forecast, available)
result = agent_output["analysis"]
recommendations = agent_output["recommendations"]
        except (ValueError, KeyError):
            available = 0

    return render_template_string(
        HTML,
        forecast=forecast.to_dict(orient="records"),
        total=f"{forecast['predicted_cash_demand'].sum():,.2f}",
        result=result,
        available=available,
         recommendations=recommendations if result else [],
    )


if __name__ == "__main__":
    app.run(debug=True)
