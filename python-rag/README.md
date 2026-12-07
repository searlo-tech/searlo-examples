# Python RAG without an LLM: search, read, chunk, rank

`rag.py` answers "which passages on the web speak to this question?" in four steps, with no LLM and no embeddings:

1. `GET /api/v1/search/web` for the question (top 3 results, 1 credit);
2. `POST /api/v1/scrape` for each result link (`formats: ["markdown"]`, 1 credit per page; the page reading endpoint is described under "Web Data" in the [API docs](https://searlo.tech/docs/full.md));
3. split each page into chunks of about 700 characters (links reduced to their text; menus and heading/list-only blocks skipped);
4. score each chunk by how often the question's keywords occur (length-normalised) and print the best 3.

It is deliberately naive: keyword counts, no stemming, no semantic ranking. Swap `score()` for an embedding model when you need better recall.

## Where the LLM goes

The last lines of `rag.py` build `context` from the best chunks. A model call would take it as grounding (kept as a comment, not run here):

```python
prompt = f"Answer using only this context and cite sources.\n\n{context}\n\nQuestion: {QUESTION}"
answer = your_llm_client.generate(prompt)
```

## Prerequisites

- A Searlo API key in `SEARLO_API_KEY` (see the [root README](../README.md))
- Python 3.10+; pinned: `requests==2.34.2`

## Run

```bash
pip install -r requirements.txt
python rag.py                                    # default question
python rag.py "what is a vector database"        # your own question
```

Errors: a missing key exits with a message; `401`, `402` (insufficient credits) and a second `429` stop the run with the status and the API's message; a `429` is retried once after `Retry-After`. A page that cannot be read (for example a site that refuses the fetch) is skipped and not charged.

## Sample output

```
question: how does retrieval augmented generation work
3 pages read, 19 chunks scored, credits charged: 4

[0.40] https://www.databricks.com/blog/rag-workflow
  Retrieval Augmented Generation (RAG) is an AI architecture pattern that connects large language models to external knowledge sources at inference time, ...

[0.29] https://aws.amazon.com/what-is/retrieval-augmented-generation/
  Retrieval-Augmented Generation (RAG) is the process of optimizing the output of a large language model, so it references an authoritative knowledge base outside of its training data sources ...
```

Results vary from run to run. Page text is third-party content; check the sites' terms before reusing it.

## Cost

1 credit for the search plus 1 per page read: 4 credits for 3 pages. A page that needs a browser to render costs more (see the docs); the run prints the credits actually charged.
