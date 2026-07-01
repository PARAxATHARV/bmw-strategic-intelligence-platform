def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []

    if not text:
        return chunks

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]

        if chunk.strip():
            chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


if __name__ == "__main__":
    sample_text = "BMW geopolitical risk and EV supply chain. " * 100

    chunks = chunk_text(sample_text)

    print(f"Total Chunks: {len(chunks)}")
    print(chunks[0][:200])