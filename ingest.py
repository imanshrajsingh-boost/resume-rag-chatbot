import pypdf
from chunking import TextChunker
from embeddings import get_embedding
from vectorstore import collection

def extract_all_page(pages):
    total_text_list = []
    for page in pages:
        e_text = page.extract_text()
        total_text_list.append(e_text)
    joined_text = " ".join(total_text_list)
    return joined_text

def ingest_pdf(pdf_path):
    reader = pypdf.PdfReader(pdf_path)
    full_text = extract_all_page(reader.pages)

    tc = TextChunker(chunksize=500, overlap=50)
    chunks = tc.chunking(full_text)

    ids_list = []
    embedding_list = []

    for index, chunk in enumerate(chunks):
        ids_list.append(f"id_{index}")
        embedding_list.append(get_embedding(chunk))

    collection.add(
        ids=ids_list,
        embeddings=embedding_list,
        documents=chunks
    )
    print(f"Ingested {len(chunks)} chunks into ChromaDB.")

if __name__ == "__main__":
    ingest_pdf("ANSH RAJ CV.pdf")