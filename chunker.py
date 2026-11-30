def split_into_chunks(text, chunk_size, overlap_percent=15):
    """
    Split text into character-based chunks.

    Example:
    chunk_size = 800
    overlap_percent = 15
    overlap = 120 characters
    step = 680 characters
    """
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if not 0 <= overlap_percent < 100:
        raise ValueError("Overlap percentage must be between 0 and 99.")

    overlap = int(chunk_size * overlap_percent / 100)
    step = chunk_size - overlap

    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start += step

    return chunks
