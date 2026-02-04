class TreeNode:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        self.children = []

from Utils.main import *
from flask import Flask, jsonify, request
import urllib.parse

app = Flask(__name__)

@app.route('/', methods=['GET'])
def check():
    return "Hi123"

@app.route('/addressscore', methods=['GET'])
def AddressScore():
    add_input = request.args.get('add_input')
    add_input = urllib.parse.unquote(add_input)
    add_input = str(add_input)
    Output = main(add_input)
    return Output

if __name__ =="__main__":
    app.run(host='0.0.0.0', port=5011, debug=True)





