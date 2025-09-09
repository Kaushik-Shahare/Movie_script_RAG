import pdfplumber

def extract_text_from_pdf(pdf_path):
    extracted_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text(x_tolerance=0, y_tolerance=0)
            if text:
                extracted_text += text + "\n"

    print( f"Extracted {len(extracted_text)} characters from the PDF." )
    print( f"Extracted text preview:\n{extracted_text[:500]}..." )

    return extracted_text.strip()
