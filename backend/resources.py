from pypdf import PdfReader
import json

def read_pdf(path: str, context: str):
    # Read LinkedIn PDF
    try:
        reader = PdfReader(path)
        file_content = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                file_content += text
    except FileNotFoundError:
        file_content = f"{context} not available"
    return file_content

def read_text(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return  f.read()

def read_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return  json.load(f)


linkedin = read_pdf("./data/linkedin_cv.pdf", "linkedin profile")
custom_cv = read_pdf("./data/custom_cv.pdf", "My cv")

# Read other data files
summary =read_text("./data/summary.txt")
style =read_text("./data/style.txt")
projects =read_text("./data/project.txt")
projects =read_text("./data/stack.txt")
about = read_text("./data/about.txt")

facts =read_json("./data/facts.json")

