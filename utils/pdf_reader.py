import pypdf

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from a PDF file.
    Args:
        pdf_file: A file-like object (e.g., from st.file_uploader) of the PDF.
    Returns:
        A string containing all the extracted text.
    """
    reader = pypdf.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text
