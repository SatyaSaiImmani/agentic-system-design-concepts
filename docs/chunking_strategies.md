# Chunking Strategies for RAG

Chunking strategies fall into 6 broad families

- Syntactic/ Rule Based
- Document Structure Aware
- Semantic/ Embedding Based
- LLM-Guided/ Agentic
- Heirarchial/ Multi-Granularity
- Learned/ Neural

## Syntactic / Rule Based Chunking Strategies

These are the most deterministic chunking strategies which are based on existing rules like charaacter counts, token counts, seperators, or language structure.

### Fixed Size Chunking (Uniform Chunking)

- Split text into equal blocks of N units with an optional overlap of M%. Here, units can be characters, tokens or words.

- Default operating ranges are 256-512 tokens with 10-20% overlap.

<p style="color:red">Major disadvantage of this strategy is that it blindly bisects the sentences, clauses and semantic units.</p>

```python
# Sample Code
class UniformChunking:
    def __init__(self, token_type: str= 'char', chunk_size: int= 128, chunk_overlap_percentage: float= 10.0):
        self.token_type = token_type
        self.chunk_size = chunk_size
        self.chunk_overlap_percentage = chunk_overlap_percentage

    def chunk(self, file_path: str):
        """
        Chunks the input file into uniform chunks based on the specified chunk size and overlap percentage.

        Args:
            file_path (str): The path to the input file to be chunked.
        """
        chunks = []
        with open(file_path, 'r') as file:
            content = file.read()
            if self.token_type == 'word':
                tokens = content.split()
                overlap = int(self.chunk_size * self.chunk_overlap_percentage / 100)

                for i in range(0, len(tokens), self.chunk_size - overlap):
                    chunk = tokens[i:i + self.chunk_size]
                    chunks.append(' '.join(chunk))
            else:
                overlap = int(self.chunk_size * self.chunk_overlap_percentage / 100)

                for i in range(0, len(content), self.chunk_size - overlap):
                    chunk = content[i:i + self.chunk_size]
                    chunks.append(chunk)
        return chunks
```

#### Uniform Chunking using LangChain

- In Langchain we use [Langchain Text Splitters](https://reference.langchain.com/python/langchain-text-splitters) for different chunking startegies.
- For Uniform chunking we use 
