"""
PDF Parser utility
"""

from pypdf import PdfReader
from typing import Optional

def extract_pdf_text(file) -> Optional[str]:
    """Extract text from PDF file"""
    try:
        reader = PdfReader(file)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        print(f"PDF extraction error: {e}")
        return None
