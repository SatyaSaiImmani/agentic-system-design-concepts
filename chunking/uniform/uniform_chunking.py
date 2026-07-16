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


