import json
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer, TfidfTransformer
from processor.utils import cosine

class SearchEngine:
    def __init__(self, index_path):
        with open(index_path, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.documents = data["documents"]
        self.vocab = data["vocabulary"]
        self.idf = np.array(data["idf"])
        self.matrix = np.array(data["matrix"])

        self.vectorizer = CountVectorizer(vocabulary=self.vocab)
        self.transformer = TfidfTransformer()
        self.transformer.idf_ = self.idf

    def query(self, text, k=5):
        counts = self.vectorizer.transform([text])
        vec = self.transformer.transform(counts).toarray()[0]
        scores = [cosine(vec, d) for d in self.matrix]
        ranked = sorted(zip(self.documents, scores), key=lambda x: x[1], reverse=True)
        return ranked[:k]
