from flask import Flask, render_template_string
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import io
import base64
import threading
import webbrowser

app = Flask(__name__)

# ---- Sample COVID Data ----
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Confirmed": [12000, 18000, 25000, 22000, 30000, 28000],
    "Recovered": [8000, 13000, 18000, 17000, 24000, 25000],
    "Deaths": [400, 600, 900, 850, 1100, 1000]
}

# Create a DataFrame using Pandas
df = pd.DataFrame(data)

# ---- Data Analysis using NumPy ----
confirmed = np.array(df["Confirmed"])
recovered = np.array(df["Recovered"])
deaths = np.array(df["Deaths"])

total_confirmed = np.sum(confirmed)
total_recovered = np.sum(recovered)
total_deaths = np.sum(deaths)

average_confirmed = np.mean(confirmed)
max_confirmed = np.max(confirmed)
max_month = df.loc[df["Confirmed"].idxmax(), "Month"]

# ---- Visualization using Matplotlib ----
plt.figure(figsize=(6, 4))
plt.plot(df["Month"], df["Confirmed"], marker='o', color='red', label='Confirmed')
plt.plot(df["Month"], df["Recovered"], marker='o', color='green', label='Recovered')
plt.plot(df["Month"], df["Deaths"], marker='o', color='gray', label='Deaths')
plt.title("COVID-19 Monthly Cases Trend")
plt.xlabel("Month")
plt.ylabel("Number of Cases")
plt.legend()
plt.grid(True)

# Save the plot to display in webpage
img = io.BytesIO()
plt.savefig(img, format='png')
img.seek(0)
plot_url = base64.b64encode(img.getvalue()).decode()

# ---- HTML Template ----
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>COVID-19 Data Dashboard</title>
    <style>
        body { font-family: Arial; background-color: #f8f9fa; text-align: center; }
        h1 { color: #333; }
        table { margin: auto; border-collapse: collapse; width: 60%; background: #fff; }
        th, td { padding: 8px 12px; border: 1px solid #ccc; }
        th { background-color: #007BFF; color: white; }
        .stats { margin: 20px auto; width: 60%; text-align: left; background: #fff; padding: 10px; border-radius: 8px; box-shadow: 0px 0px 5px #bbb; }
        img { margin-top: 20px; border-radius: 10px; box-shadow: 0px 0px 10px #888; }
        .highlight { color: red; font-weight: bold; }
    </style>
</head>
<body>
    <h1>🦠 COVID-19 Monthly Data Dashboard</h1>

    <div class="stats">
        <h3>Summary</h3>
        <p><b>Total Confirmed:</b> {{total_confirmed}}</p>
        <p><b>Total Recovered:</b> {{total_recovered}}</p>
        <p><b>Total Deaths:</b> {{total_deaths}}</p>
        <p><b>Average Monthly Confirmed Cases:</b> {{average_confirmed}}</p>
        <p><b>Highest Cases Recorded:</b> {{max_confirmed}} in <span class="highlight">{{max_month}}</span></p>
    </div>

    <h3>Monthly Data</h3>
    {{table|safe}}

    <h3>COVID-19 Trend Graph</h3>
    <img src="data:image/png;base64,{{plot_url}}" alt="COVID-19 Trend Graph">
</body>
</html>
"""

@app.route('/')
def dashboard():
    # Convert DataFrame to HTML
    table_html = df.to_html(classes='data', index=False)
    return render_template_string(HTML_TEMPLATE,
                                  total_confirmed=total_confirmed,
                                  total_recovered=total_recovered,
                                  total_deaths=total_deaths,
                                  average_confirmed=round(average_confirmed, 2),
                                  max_confirmed=max_confirmed,
                                  max_month=max_month,
                                  plot_url=plot_url,
                                  table=table_html)

# ---- Function to open browser automatically ----
def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000/")

if __name__ == '__main__':
    # Run the Flask app and open browser automatically
    threading.Timer(1.0, open_browser).start()
    app.run(debug=False)
