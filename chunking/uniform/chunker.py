from uniform_chunking import UniformChunking
import argparse

def main(**args):
    """
    Main function to execute the uniform chunking process.

    Args:
        **args: Arbitrary keyword arguments containing the parameters for chunking.
            - token_type (str): The type of tokenization ('word' or 'character').
            - chunk_size (int): The size of each chunk.
            - chunk_overlap_percentage (float): The percentage of overlap between chunks.
            - file_path (str): The path to the input file to be chunked.
    """
    token_type = args.get('token_type', 'word')
    chunk_size = args.get('chunk_size', 100)
    chunk_overlap_percentage = args.get('chunk_overlap_percentage', 10.0)
    file_path = args.get('file_path')

    if not file_path:
        raise ValueError("file_path is required.")

    chunker = UniformChunking(token_type, chunk_size, chunk_overlap_percentage)
    chunks = chunker.chunk(file_path)

    for i, chunk in enumerate(chunks):
        print(f"Chunk {i + 1}:\n{chunk}\n")

if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description="Uniform Chunking of a File")
    parser.add_argument('--token_type', type=str, default='word', help="Type of tokenization ('word' or 'character')")
    parser.add_argument('--chunk_size', type=int, default=100, help="Size of each chunk")
    parser.add_argument('--chunk_overlap_percentage', type=float, default=10.0, help="Percentage of overlap between chunks")
    parser.add_argument('--file_path', type=str, required=True, help="Path to the input file to be chunked")

    args = parser.parse_args()
    main(**vars(args))

