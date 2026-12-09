
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Bank Cash Management AI Agent</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f1f5f9;
            margin: 0;
            color: #172554;
        }
        header {
            background: #102a56;
            color: white;
            padding: 25px;
            text-align: center;
        }
        .container {
            max-width: 1000px;
            margin: 30px auto;
            padding: 20px;
        }
        .cards {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 18px;
        }
        .card {
            background: white;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #0001;
        }
        .card h3 { color: #64748b; }
        .value { font-size: 25px; font-weight: bold; }
        .section {
            background: white;
            padding: 25px;
            margin-top: 20px;
            border-radius: 12px;
        }
        footer {
            text-align: center;
            padding: 20px;
            color: #64748b;
        }
    </style>
</head>
<body>
    <header>
        <h1>Bank Cash Management AI Agent</h1>
        <p>Bank Branch Cash Demand Forecasting & Optimization</p>
    </header>

    <div class="container">
        <h2>Dashboard Overview</h2>

        <div class="cards">
            <div class="card">
                <h3>Forecast Period</h3>
                <div class="value">7 Days</div>
            </div>
            <div class="card">
                <h3>Forecasting Model</h3>
                <div class="value">Coming Soon</div>
            </div>
            <div class="card">
                <h3>Optimization</h3>
                <div class="value">Pending</div>
            </div>
        </div>

        <div class="section">
            <h2>AI Agent</h2>
            <p>
                This system will analyze historical cash data,
                forecast future cash demand, optimize cash reserves
                and generate recommendations for bank branches.
            </p>
            <p><b>Current Status:</b> Development in progress.</p>
        </div>

        <div class="section">
            <h2>Project Information</h2>
            <p>Project: Bank Branch Cash Demand Forecasting and Optimization</p>
            <p>Data: Public and clearly labelled simulated data</p>
            <p>Technology: Python, Flask, Machine Learning</p>
        </div>
    </div>

    <footer>BS Mathematics Final Year Project | 2026–2027</footer>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
