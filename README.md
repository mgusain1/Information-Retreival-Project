Project Overview

This project implements a simple end-to-end Information Retrieval (IR) system.
It includes:

A Scrapy crawler that collects web pages starting from a seed URL

A TF-IDF index builder

A query processor that ranks documents and generates results.csv

A Jupyter notebook documenting the entire workflow

The system follows the same architecture discussed in class:
crawl → index → search → evaluate.

Final/
│
├── crawl/
│   ├── spiders/
│   │   └── main_spider.py
│   ├── pipelines.py
│   ├── items.py
│   ├── crawled_pages/        ← HTML pages saved here after crawling
│
├── index/
│   └── build_index.py        ← Builds index.json
│
├── processor/
│   ├── run_queries.py        ← Generates results.csv
│   ├── queries.csv
│
├── Project_Notebook.ipynb
├── results.csv

How to Run the System
1. Run the Web Crawler
Running this command in the CLI ->  python -m scrapy runspider crawl/spiders/main_spider.py -a seed=https://en.wikipedia.org/wiki/Information_retrieval -a max_pages=9 -a max_depth=2

What happens:

The crawler starts from the Wikipedia “Information Retrieval” page

It follows links until it reaches at most 9 pages and depth 2

Every HTML file is saved into: crawl/crawled_pages

Let the crawler run until you see enough HTML files appear.
Once they are created, you can safely stop the crawler using: ctrl + C

2. Build the TF-IDF Index

Run: python -m index.build_index

Result:

It generates a new file: index/index.json

This file contains:

vocabulary

idf values

TF-IDF matrix

document names

This is the file used by the query processor.

3. Generate Search Results

Run: python -m processor.run_queries

Result:

You should see:  results.csv generated in processor/queries 
