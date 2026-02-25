import re

def detect_chapter(text):
    match = re.search(r'(Chapter\s+\d+.*)', text, re.IGNORECASE)
    return match.group(1) if match else None


def chunk_text(paragraphs, chunk_size, overlap):
    chunks = []
    current_chunk = ""

    for para in paragraphs:
        if len(current_chunk) + len(para) < chunk_size:
            current_chunk += " " + para
        else:
            chunks.append(current_chunk.strip())
            current_chunk = current_chunk[-overlap:] + " " + para

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks
