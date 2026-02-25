import fitz
from utils.pdf_utils import chunk_text, detect_chapter

def process_pdf(req):
    doc = fitz.open(req.file_path)
    all_chunks = []
    current_chapter = "Unknown"

    for page_num in range(req.start_page, len(doc)):
        text = doc[page_num].get_text("text")

        chapter = detect_chapter(text)
        if chapter:
            current_chapter = chapter

        paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
        chunks = chunk_text(paragraphs, req.chunk_size, req.overlap)

        for chunk in chunks:
            all_chunks.append({
                "text": chunk,
                "page": page_num,
                "chapter": current_chapter
            })

    return {"chunks": all_chunks}
