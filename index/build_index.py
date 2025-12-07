import os
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from index.utils import extract_text

base = os.path.dirname(__file__)
crawl_dir = os.path.join(base, "..", "crawl", "crawled_pages")
files = sorted([f for f in os.listdir(crawl_dir) if f.endswith(".html")])

docs = []
doc_ids = []

for f in files:
    path = os.path.join(crawl_dir, f)
    with open(path, "r", encoding="utf-8", errors="ignore") as page:
        html = page.read()
        text = extract_text(html)
        docs.append(text)
        doc_ids.append(f)

vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(docs).toarray()

index = {
    "documents": doc_ids,
    "vocabulary": vectorizer.vocabulary_,
    "idf": vectorizer.idf_.tolist(),
    "matrix": matrix.tolist()
}

out_path = os.path.join(base, "index.json")
with open(out_path, "w", encoding="utf-8") as out:
    json.dump(index, out)
