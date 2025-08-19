from fastapi import FastAPI
from service.pdf_service import PDFService
import os
from fastapi.responses import HTMLResponse
app = FastAPI()

DEMO_PDF_PATH = os.path.join(os.path.dirname(__file__), "demo.pdf")

def text_to_html(text: str) -> str:
    html_content =  f"""
    <html>
        <head>
            <title>PDF Content</title>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.5; padding: 20px; }}
                pre {{ white-space: pre-wrap; word-wrap: break-word; }}
            </style>
        </head>
        <body>
            <h2>PDF Content:</h2>
            <pre>{text}</pre>
        </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/api/hello")
def read_root():
    return {"message": "Hello from FastAPI 🚀"}


@app.get("/pymupdf/demo")
def read_pdf():
    

    if not os.path.exists(DEMO_PDF_PATH):
        return {"error": "demo.pdf not found in api/ folder"}

    text = PDFService.extract_text_pymupdf(DEMO_PDF_PATH)
    return text_to_html(text)

@app.get("/unstructured/demo")
def read_pdf():
    if not os.path.exists(DEMO_PDF_PATH):
        return {"error": "demo.pdf not found in api/ folder"}

    text = PDFService.extract_text_unstructured(DEMO_PDF_PATH)
    
    return text_to_html(text)

@app.get("/easyocr/demo")
def read_pdf():
    if not os.path.exists(DEMO_PDF_PATH):
        return {"error": "demo.pdf not found in api/ folder"}

    text = PDFService.extract_text_easyocr(DEMO_PDF_PATH)
    return text_to_html(text)

@app.get("/pytesseract/demo")
def read_pdf():
    if not os.path.exists(DEMO_PDF_PATH):
        return {"error": "demo.pdf not found in api/ folder"}

    text = PDFService.extract_text_pytesseract(DEMO_PDF_PATH)
    return text_to_html(text)
