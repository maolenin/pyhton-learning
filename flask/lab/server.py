from flask import Flask, make_response

app = Flask(__name__)

@app.route("/")
def index():
  return "hello world"
  
# return with tuple
@app.route("/no_content")
def no_content():
  return ({"message": "No content found"}, 204)

# return with make response

@app.route("/exp")
def index_explicit():
  resp = make_response({"message": "hello world"})
  resp.status_code = 200
  return resp
