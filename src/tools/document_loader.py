"""Tools for document loading and classification output."""

from pathlib import Path
from typing import Literal

from pypdf import PdfReader

from src.schemas.classification import ClassificationResult


def load_pdf_content(file_path: str) -> str:
    """
    Load a PDF file and extract its text content.

    Args:
        file_path: Path to the PDF file (absolute or relative).

    Returns:
        Extracted text from the PDF. If the PDF has no extractable text
        (e.g. scanned image), returns a message indicating manual/OCR is needed.

    Raises:
        FileNotFoundError: If the file does not exist.
        ValueError: If the file is not a PDF or cannot be read.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"PDF not found: {file_path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"Not a PDF file: {file_path}")

    reader = PdfReader(path)
    parts = []
    for page in reader.pages:
        text = page.extract_text()
        if text and text.strip():
            parts.append(text.strip())
        else:
            parts.append("[Page with no extractable text - possibly scanned image]")

    if not parts:
        return "[No text could be extracted. Document may be scanned; consider OCR or vision-based analysis.]"

    return "\n\n".join(parts)


def submit_classification(
    label: Literal["Cease", "Uncertain", "Irrelevant"],
    confidence: float,
    explanation: str,
) -> str:
    """
    Submit the classification result for a Cease & Desist document.
    Call this after analyzing the document content with your classification decision.
    """
    result = ClassificationResult(
        label=label,
        confidence=confidence,
        explanation=explanation,
    )
    return result.model_dump_json()
