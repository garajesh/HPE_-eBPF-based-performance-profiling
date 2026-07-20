from flask import Flask
import requests

app = Flask(__name__)

@app.route('/')
def home():

    response = requests.get("http://product-service/products")

    products = response.json()

    html = "<h1>Frontend Service</h1>"

    html += "<h2>Products:</h2><ul>"

    for product in products:
        html += f"<li>{product['name']}</li>"

    html += "</ul>"

    return html

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)