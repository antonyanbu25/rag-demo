# Basic RAG Demo

A minimal Retrieval-Augmented Generation (RAG) system: it retrieves the most
relevant document for a question, hands it to Claude, and Claude answers from
that information rather than from its own memory.

## The idea

A language model only "knows" what it was trained on — it doesn't know your
company's policies, manuals, or data. RAG solves this by giving the model the
relevant information *at question time*. Think of it as the difference between
a closed-book exam (the model answers from memory) and an open-book exam (the
model looks up the right page first, then answers).

## What it does

1. Holds a small knowledge base (return policy, shipping, price match, support hours)
2. **Retrieves** the document most relevant to the customer's question
3. **Augments** the prompt with that retrieved document
4. **Generates** an answer using only the retrieved information (so it doesn't hallucinate)

## Example

> **Q:** "How long do I have to return an item?"
> Retrieves the returns policy → answers "30 days from the date of delivery."

The model has no built-in knowledge of this return policy — the retrieval step
supplies it just in time.

## How it works

Built with the Anthropic Claude API. Retrieval here uses simple keyword overlap
to find the most relevant document. The prompt instructs the model to answer
*only* from the retrieved text, which is what keeps it grounded.

## Honest limitations (and what production RAG adds)

This demo retrieves by **keyword matching**, which only works when the question
shares words with the document. A real system uses **embeddings and semantic
search** — matching by *meaning*, not exact words — so a question like "what's
your refund timeframe?" would still find the "return window" document even with
no shared words. At scale, those embeddings live in a vector database for fast
search across many documents. The *shape* is identical to this demo; only the
retrieval step gets smarter.

## Why I built it

I spent ~10 years leading customer-experience solution engineering teams.
I built this to understand RAG hands-on — how retrieval, grounding, and
generation fit together — so I can reason about when RAG is the right tool
for a customer's use case (vs. a larger prompt or fine-tuning).

## Tech

Python · Anthropic Claude API

## Possible next steps

- Replace keyword retrieval with embeddings / semantic search
- Use a real document set (policy pages, product docs) instead of sample strings
- Add retrieval of multiple relevant chunks, not just the single best match
- Add an evaluation set to measure answer accuracy
```
