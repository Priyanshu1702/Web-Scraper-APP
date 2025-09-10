from flask import Flask, render_template, request, send_file
from scraper import scrape_quotes
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scrape', methods=['POST'])
def scrape():
    url = request.form.get('url')
    fields = request.form.getlist('fields')  # ['quote', 'author']
    use_selenium = request.form.get('use_selenium') == 'on'

    df = scrape_quotes(url, fields, use_selenium=use_selenium)

    if df.empty:
        return render_template('index.html', error="Failed to scrape. Try another URL or check options.")

    return render_template('index.html',
                           tables=[df.to_html(classes='table table-bordered')],
                           csv_ready=True,
                           previous_url=url,
                           selected_fields=fields,
                           selenium_enabled=use_selenium)

@app.route('/download')
def download():
    if os.path.exists("output.csv"):
        return send_file("output.csv", as_attachment=True)
    return "File not found."

if __name__ == '__main__':
    app.run(debug=True)
