# from flask import Flask, render_template

# app = Flask(__name__)

# @app.route("/")
# def hello_world():
#     return render_template("index.html", title="Hello")


from flask import Flask, request, Response
from flask_cors import CORS
import json
app = Flask(__name__)
CORS(app)
times = {}


@app.route("/")
def hello() -> str:
    return '<span style="color: pink;">Hello world this is a bear</span>'

@app.route("/boot")
def helloboot() -> str:
    return '<span style="color: pink;">Hello world this is a boot</span>'

@app.route("/savethetime", methods = ['POST'])
def savethetime() -> Response:
    jsontime = request.json #payload in json format #Help sorry what is in request.json??--> refer to video recording it is the things we typed in postman Body raw as JSON and posted to /savethetime
    print(jsontime)
    times[jsontime['time']] = jsontime['task'] #expects an 'task' key and a 'time' key from whatever that is received in request.json and stored in jsontime
    print("this is my dictionary:", times)
    return Response(status=200)

@app.route("/fetchthetime", methods = ['GET'])
def fetchTheTime() -> Response:
    rawJson = json.dumps(times)
    return Response(rawJson, mimetype='application/json')

if __name__ == "__main__":
    app.run()

#https://web.postman.co/workspace/2d870f6e-0f6c-4df4-8a8d-341c1b0a8667/request/39748184-66939146-a14d-46fd-9155-7b58bb0a2b0c
#curl from F12 Network in the browser is the command line url 