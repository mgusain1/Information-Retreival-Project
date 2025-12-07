from flask import Flask, request, jsonify
from processor.search_engine import SearchEngine
import os

base = os.path.dirname(__file__)
index_path = os.path.join(base, "..", "index", "index.json")

engine = SearchEngine(index_path)

app = Flask(__name__)

@app.get("/search")
def search():
    q = request.args.get("q", "")
    if not q:
        return jsonify([])
    result = engine.query(q, k=9)
    return jsonify(result)

if __name__ == "__main__":
    app.run()
