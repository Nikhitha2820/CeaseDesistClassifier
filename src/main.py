"""
Entry point to run the classifier (Phase 1: single agent).
Usage:
  From project root with PYTHONPATH=. :
    python -m src.main <path_to_pdf>
  Or use ADK CLI:
    adk run agent
    Then in the chat, send the path to your PDF (e.g. data/samples/doc.pdf).
"""

import sys
from pathlib import Path

# Ensure project root is on path when running as python -m src.main
_project_root = Path(__file__).resolve().parent.parent
if str(_project_root) not in sys.path:
    sys.path.insert(0, str(_project_root))


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <path_to_pdf>")
        print("Or run interactive agent: adk run agent")
        sys.exit(1)

    pdf_path = sys.argv[1]
    if not Path(pdf_path).exists():
        print(f"File not found: {pdf_path}")
        sys.exit(1)

    # Phase 1: Load and classify via tools directly for scriptable use
    from src.tools.document_loader import load_pdf_content

    content = load_pdf_content(pdf_path)
    print(f"Loaded {len(content)} chars from {pdf_path}")
    print("--- Content preview (first 500 chars) ---")
    print(content[:500])
    print("---")
    print("For full classification, run: adk run agent")
    print("Then in the chat, send the path to your PDF.")


if __name__ == "__main__":
    main()
