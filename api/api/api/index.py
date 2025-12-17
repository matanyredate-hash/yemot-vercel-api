from flask import Flask, request
from flask import Response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def main():
    return Response("id_list_message=t-החיבור עובד", mimetype="text/plain")

if __name__ == "__main__":
    app.run()
