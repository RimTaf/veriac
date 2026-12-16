import csv 
import json
from pathlib import Path
from pypdf import PdfReader

RAW_DIR = Path("data/raw")
OUT_FILE = Path("data/processed/chunks.jsonl")
CHUNK_WORDS = 350
OVERLAP_WORDS = 50

def load_sources():
    doc_ids = []
    with open("data/sources.csv") as f:
        reader = csv.DictReader(f)
        for row in reader:
            doc_id = row["doc_id"]
            doc_ids.append(doc_id)
    return doc_ids

def split_into_chunks(words):
    step= CHUNK_WORDS - OVERLAP_WORDS
    chunks = []

    for start in range(0, len(words), step):
        chunk = words[start:start + CHUNK_WORDS]
        chunks.append(chunk)
        if start + CHUNK_WORDS >=len(words):
            break
    return chunks

def main():
    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    total_chunks = 0

    with open(OUT_FILE, "w", encoding="utf-8") as out:
        for doc_id in load_sources():
            pdf_path = RAW_DIR / f"{doc_id}.pdf"
            if not pdf_path.exists():
                print(f"Missing file: {pdf_path} (skipped)")
                continue

            reader = PdfReader(pdf_path)
            doc_chunks = 0
            empty_pages = 0

            for page_num, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                words = text.split()
                if not words:                 # e.g. the scanned page
                    empty_pages += 1
                    continue

                for i, chunk_words in enumerate(split_into_chunks(words), start=1):
                    record = {
                        "doc_id": doc_id,
                        "page": page_num,
                        "chunk_id": f"{doc_id}_p{page_num}_c{i}",
                        "text": " ".join(chunk_words),
                    }
                    out.write(json.dumps(record, ensure_ascii=False) + "\n")
                    doc_chunks += 1

            total_chunks += doc_chunks
            print(f"{doc_id}: {len(reader.pages)} pages, "
                  f"{doc_chunks} chunks, {empty_pages} empty pages")

    print(f"Done: {total_chunks} chunks written to {OUT_FILE}")


if __name__ == "__main__":
    main()