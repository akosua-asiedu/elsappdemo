import os
from flask import Flask, send_from_directory

application = Flask(__name__)
app = application

@application.route('/')
def home():
    return send_from_directory(os.path.dirname(__file__), 'index.html')

if __name__ == '__main__':
    application.run(host='0.0.0.0', port=5000)
