import fitz
from database.chroma_db import insert_chunks

def extract_text_from_pdf(filepath: str) -> str: 
    """
    Opens a PDF file and extracts all the text into a single string.
    """

    # 1. Open the document
    doc = fitz.open(filepath)
    text = ""

    # 2. Iterate through every page in the PDF
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        text += page.get_text("text")

    return text

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
    """
    Splits a massive text string into smaller chunks.
    Overlap ensures context isn't lost between chunk borders.
    """
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size

        # Extract the slice of string
        chunk = text[start:end]
        chunks.append(chunk)

        # Move the start pointer forward, but step backward by 'overlap'
        start = end - overlap
    
    return chunks

if __name__ == "__main__":
    try:
        sample_text = extract_text_from_pdf("../sample.pdf")
        print(f"Extracted {len(sample_text)} total characters.")
        
        my_chunks = chunk_text(sample_text)
        print(f"Created {len(my_chunks)} chunks!")
        print("\n--- First chunk --")
        print(my_chunks[0])
        print("\n--- Second chunk --")
        print(my_chunks[1])

        print("Sending chunks to ChromaDB...")
        insert_chunks("my_pdf_collection", my_chunks)
    except Exception as e:
        print(f"❌ Error: {e}")