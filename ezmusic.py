from flask import Flask, session

app = Flask(__name__)
app.secret_key = "1234" # talvez mudar

from views import *

if __name__ == "__main__":
    app.run(host='0.0.0.0', port='8802')