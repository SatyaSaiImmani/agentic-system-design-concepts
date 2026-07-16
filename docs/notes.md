# Basic Semantic RAG

Semantic RAG is an AI Technique where it grounds an LLM response to existing close sourced data.

This allows to break the documents into coherent chunks of data, embed them and reranks them to find similarities with the request.
## Embeddings:

- A vector represntation of Character data.
- These embeddings are used by LLM's to understand the language or Natural Language in an efficient way.
- These embeddings should be stored in vector databases for the LLM's to maintain the context of the current session.

Data is chunked $\rightarrow$ embedded $\rightarrow$ and stored in vector databases.


## LangChain

 LangChain provides create_agent: a minimal, highly configurable harness. The harness is everything around the model loop: the prompt, the tools, and any middleware that shapes behavior. Start with the primitives and compose exactly what your use case needs.

