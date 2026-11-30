from pathlib import Path

from pdf_loader import load_pdf
from chunker import split_into_chunks
from analyzer import show_chunk_statistics, show_random_chunks, find_answer_chunks
from questions import QUESTIONS

PDF_PATH = Path(__file__).parent / "sample_knowledge_base.pdf"
CHUNK_SIZES = [300, 800, 1500]
OVERLAP_PERCENT = 15


def main():
    print("\n" + "=" * 65)
    print("                 LAB 9: CHUNK EXPLORER")
    print("=" * 65)

    # 1. Load PDF and print page count + first page metadata
    pages, full_text, metadata = load_pdf(PDF_PATH)

    print("\nPDF INFORMATION")
    print("-" * 65)
    print(f"File name: {PDF_PATH.name}")
    print(f"Total pages: {len(pages)}")
    print("First page metadata:")
    for key, value in metadata.items():
        print(f"  {key}: {value}")

    print(f"\nTotal extracted characters: {len(full_text)}")

    if not full_text.strip():
        print("No readable text was extracted from this PDF.")
        return

    # 2. Create chunks for all three settings
    all_chunks = {}

    for chunk_size in CHUNK_SIZES:
        chunks = split_into_chunks(
            full_text,
            chunk_size=chunk_size,
            overlap_percent=OVERLAP_PERCENT
        )
        all_chunks[chunk_size] = chunks

    # 3. Print statistics and five random chunks for each setting
    for chunk_size, chunks in all_chunks.items():
        show_chunk_statistics(chunks, chunk_size)
        show_random_chunks(chunks)

    # 4. Test the three questions for every chunk setting
    print("\n" + "=" * 65)
    print("QUESTION TESTING")
    print("=" * 65)
    print("This checks whether each expected answer phrase appears in a chunk.")
    print("If no chunk contains the phrase, the result is recorded as None.")

    for chunk_size, chunks in all_chunks.items():
        print(f"\nCHUNK SIZE: {chunk_size} CHARACTERS")
        print("-" * 65)

        for number, question in enumerate(QUESTIONS, start=1):
            matching_chunks = find_answer_chunks(
                chunks,
                question["answer_phrase"]
            )

            print(f"\nQuestion {number}: {question['question']}")
            if matching_chunks:
                print("Answer found in chunk(s):", matching_chunks)
            else:
                print("Answer found in chunk: None")

    # 5. Conclusion
    print("\n" + "=" * 65)
    print("CONCLUSION")
    print("=" * 65)
    print("Compare the chunk counts, average lengths, random samples, and")
    print("question results above. Then write your own short conclusion.")
    print("\nSuggested conclusion format:")
    print("I would choose the ______ character setting because __________.")
    print("\nLab 9 completed successfully!")


if __name__ == "__main__":
    main()
