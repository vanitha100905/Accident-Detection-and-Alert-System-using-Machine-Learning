from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')  # Live CCTV feed page

@app.route('/alerts')
def alerts():
    return render_template('alerts.html')  # Alerts page

if __name__ == '__main__':
    app.run(debug=True)
