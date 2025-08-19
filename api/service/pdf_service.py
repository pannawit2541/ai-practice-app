import fitz
from unstructured.partition.auto import partition
from pdf2image import convert_from_path
import easyocr
import numpy as np
import pytesseract

def convert_pdf_to_images(file_path: str) -> list:
        """
        Convert PDF pages to images.
        """
        images = convert_from_path(file_path, dpi=600)
        return images
    
class PDFService:
    
    @staticmethod
    def extract_text_pymupdf(file_path: str) -> str:
        text = ""
        with fitz.open(file_path) as doc:
            for page in doc:
                text += page.get_text()
        return text
    
    @staticmethod
    def extract_text_unstructured(file_path: str) -> str:
     
        elements = partition(file_path)
        text = ""
        for element in elements:
                text += f"{element.category}: {element.text}\n"
        return text
    
    @staticmethod
    def extract_text_easyocr(file_path: str) -> str:
        
        reader = easyocr.Reader(['th'])
        
        extracted_text = ""
        pages = convert_pdf_to_images(file_path)
        for i, page_image in enumerate(pages):
            # Perform OCR on the image
            page_array = np.array(page_image)
            results = reader.readtext(page_array)

        # Concatenate the extracted text
            for (bbox, text, prob) in results:
                extracted_text += text + "\n"
            
        return extracted_text
    
    
    @staticmethod
    def extract_text_pytesseract(file_path: str) -> str:
        text_data = ''
        pages = convert_pdf_to_images(file_path)
        for page in pages:
            text = pytesseract.image_to_string(page, lang="tha+eng")
            text_data += text + '\n'
            
        return text_data

