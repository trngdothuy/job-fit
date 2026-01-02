# to parse resumes pdf or docs
from pathlib import Path
import pdfplumber

def read_text(file_path: str) -> str:
    path = Path(file_path)
    
    if path.suffix == ".pdf":
        print("Converting pdf file..")
        return _read_pdf(path)
    else:
        return path.read_text(encoding="utf-8")
    
def _read_pdf(path: Path) -> str:
    text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text.append(page.extract_text() or "")
    return "\n".join(text)

# TODO: add for docs