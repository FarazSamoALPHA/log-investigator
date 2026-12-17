# Log Investigator

Groups similar errors with TF-IDF and DBSCAN and charts them over time.

## Run
```
python -m pip install -r requirements.txt
python -m uvicorn api:app
```
Open http://127.0.0.1:8000 (API docs: /docs). AI features need Ollama.

## Test
`python -m pytest`

## Limitations
One log format only. Made-up sample log. AI suggestions can be wrong.
