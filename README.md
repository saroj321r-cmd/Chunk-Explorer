# Lab 9: Chunk Explorer (Python Project)

This is a normal Python project made with `.py` files. It does not require a Jupyter Notebook.

## Project files

- `main.py` — runs the complete lab.
- `pdf_loader.py` — loads the PDF, extracts text, and reads page information.
- `chunker.py` — splits text into chunks with overlap.
- `analyzer.py` — calculates statistics, prints random chunks, and finds answer chunks.
- `questions.py` — contains the three test questions and expected answer phrases.
- `sample_knowledge_base.pdf` — sample PDF used for this lab.
- `requirements.txt` — required Python library.

## Run on Mac

1. Extract the ZIP file.
2. Open the extracted folder in VS Code.
3. Open **Terminal → New Terminal**.
4. Run:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 main.py
```

The program will automatically load `sample_knowledge_base.pdf` and run all five parts of the lab.

## Use another PDF

Put your permitted PDF in this same folder. Open `main.py` and change:

```python
PDF_PATH = Path(__file__).parent / "sample_knowledge_base.pdf"
```

to your PDF filename, for example:

```python
PDF_PATH = Path(__file__).parent / "my_document.pdf"
```

Then edit the three questions and their `answer_phrase` values in `questions.py`. The answer phrase should be an exact phrase present in the PDF. The program searches for that phrase in each chunk; it does not use an AI model or semantic search.

## Important note about the question test

This lab uses exact phrase matching so that the chunk containing a known answer can be identified transparently. If the answer phrase is split across chunk boundaries, the program may report `None` for an individual chunk. That is useful to observe when comparing chunk sizes.
# Chunk-Explorer
