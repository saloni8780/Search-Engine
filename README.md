# Search Engine

The project focuses on how search engines preprocess text, index documents, and rank results using **TF-IDF relevance scoring**, without relying on machine learning models or external search libraries.

---

## Project Overview

This project demonstrates how internship/job listings can be searched and ranked based on **skill relevance** rather than simple title matching or database queries.

---

## What This Project Does

* Loads internship/job data from structured JSON
* Preprocesses job descriptions, roles, and skills
* Builds an **inverted index** for efficient lookup
* Processes user search queries
* Ranks jobs using **TF-IDF–style relevance scoring**
* Displays the most relevant job results

---

## System Architecture

```
Job Data (JSON)
      ↓
Text Preprocessing
      ↓
Document Creation
      ↓
Inverted Index
      ↓
TF-IDF Ranking
      ↓
Ranked Job Results
```
---

## Core Components

### Data Loading (`load_data.py`)

* Job listings are stored in JSON format
* Each job includes company, role, skills, and description
* Keeps the system data-driven and extensible

---

### Text Preprocessing (`preprocess.py`)

* Converts text to lowercase
* Removes punctuation and noise
* Tokenizes text into words

This ensures consistent comparison between job documents and user queries.

---

### Document Construction (`index_builder.py`)

* Combines job role, description, and skills into a single document
* Each job becomes a searchable text document

---

### Inverted Index (`inverted_index.py`)

* Builds a mapping from **term → job IDs**
* Enables efficient lookup of relevant jobs
* Mimics the core data structure used in real search engines

---

### Ranking Logic (`ranking.py`)

* Implements **TF-IDF relevance scoring**
* Calculates:

  * Term Frequency (TF)
  * Inverse Document Frequency (IDF)
* Computes a relevance score for each job based on query terms

Jobs are ranked based on how well their content matches the user’s query.

---

### Search Interface (`search_engine.py`)

* Accepts user queries from the terminal
* Processes queries using the same preprocessing pipeline
* Displays top-ranked job results with relevance scores

---

## How Scoring Works (Conceptually)

For each job:

```
Relevance Score = Σ (TF(term) × IDF(term))
```

* Rare, meaningful skills get higher weight
* Common words contribute less
* Results are ranked by relative relevance

---

## What This Project Intentionally Avoids

* Machine learning models
* Embeddings or semantic search
* External search libraries (Elasticsearch, etc.)

The focus is on **understanding fundamentals**, not using black-box tools.

---

## Why This Project Is Valuable

* Demonstrates understanding of search engine internals
* Shows strong foundations in information retrieval
* Implements real-world data structures and ranking logic
* Clean, modular backend design

This is **not a CRUD or SQL-based search** — the ranking logic is implemented manually.

---

## Example Queries

* `cloud intern`
* `video editing intern`
* `ai research`

Results are ranked based on keyword relevance across job descriptions and skills.



