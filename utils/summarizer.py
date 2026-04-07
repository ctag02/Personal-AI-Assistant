"""Text summarization feature."""
import PyPDF2
import docx
import io
from typing import Optional
from utils.common import generate_ai_response
from templates.prompts import SUMMARIZER_PROMPTS


def extract_text_from_pdf(file) -> str:
    """Extract text from PDF file."""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to read PDF: {str(e)}")


def extract_text_from_docx(file) -> str:
    """Extract text from DOCX file."""
    try:
        doc = docx.Document(file)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text.strip()
    except Exception as e:
        raise Exception(f"Failed to read DOCX: {str(e)}")


def extract_text_from_file(file, file_type: str) -> str:
    """Extract text based on file type."""
    if file_type == "pdf":
        return extract_text_from_pdf(file)
    elif file_type in ["docx", "doc"]:
        return extract_text_from_docx(file)
    elif file_type == "txt":
        return file.getvalue().decode('utf-8')
    else:
        raise ValueError(f"Unsupported file type: {file_type}")


def summarize_text(text: str, length: str = "medium") -> str:
    """Summarize given text.
    
    Args:
        text: Text to summarize
        length: Summary length ('brief', 'medium', 'detailed')
        
    Returns:
        Summarized text
    """
    if not text or not text.strip():
        raise ValueError("Text cannot be empty")
    
    # Get appropriate prompt template
    length_key = length.lower()
    if length_key not in SUMMARIZER_PROMPTS:
        length_key = 'medium'
    
    prompt_config = SUMMARIZER_PROMPTS[length_key]
    prompt = prompt_config['template'].format(text=text)
    system_message = prompt_config['system']
    
    # Generate summary
    try:
        summary = generate_ai_response(prompt, system_message)
        return summary
    except Exception as e:
        raise Exception(f"Summarization failed: {str(e)}")