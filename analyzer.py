import random
from statistics import mean


def show_chunk_statistics(chunks, chunk_size):
    """Print total chunk count and average chunk length."""
    lengths = [len(chunk) for chunk in chunks]
    average_length = mean(lengths) if lengths else 0

    print("\n" + "=" * 65)
    print(f"CHUNK SIZE: {chunk_size} CHARACTERS")
    print("=" * 65)
    print(f"Total number of chunks: {len(chunks)}")
    print(f"Average chunk length: {average_length:.2f} characters")


def show_random_chunks(chunks):
    """Print five random chunks, or all chunks if fewer than five exist."""
    print("\nFIVE RANDOM CHUNKS")
    print("-" * 65)

    if not chunks:
        print("No chunks available.")
        return

    selected_chunks = random.sample(chunks, min(5, len(chunks)))

    for number, chunk in enumerate(selected_chunks, start=1):
        print(f"\nRandom chunk {number}:")
        print(chunk)


def find_answer_chunks(chunks, answer_phrase):
    """Return 1-based chunk numbers containing the expected answer phrase."""
    matches = []

    for index, chunk in enumerate(chunks, start=1):
        if answer_phrase.lower() in chunk.lower():
            matches.append(index)

    return matches
