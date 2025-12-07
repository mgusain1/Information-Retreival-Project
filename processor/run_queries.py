import csv
from processor.search_engine import SearchEngine

engine = SearchEngine("index/index.json")

queries_path = "processor/queries/queries.csv"
results_path = "processor/queries/results.csv"

results = []

with open(queries_path, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        qid = row["query_id"]
        text = row["query_text"]

        ranked = engine.query(text, k=3)

        rank = 1
        for doc, score in ranked:
            results.append({
                "query_id": qid,
                "rank": rank,
                "document_id": doc.replace(".html", "")
            })
            rank += 1

with open(results_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["query_id","rank","document_id"])
    writer.writeheader()
    writer.writerows(results)

print("results.csv successfully generated!")
