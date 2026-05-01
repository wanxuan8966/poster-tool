import os
from flask import Flask, render_template

app = Flask(__name__)
TEMPLATE_PATH = os.path.join(os.path.dirname(__file__), 'template.svg')

with open(TEMPLATE_PATH, 'r', encoding='utf-8') as f:
    TEMPLATE_SVG = f.read()


@app.route('/')
def index():
    return render_template('index.html', svg_content=TEMPLATE_SVG)


if __name__ == '__main__':
    app.run(debug=True, port=5003)
