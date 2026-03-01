import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_path: str) -> str:
    """
    #[PT] Extrai o texto limpo de manuais em PDF (ex: manuais de prensas hidráulicas da Kognos).
    """
    try:
        doc = fitz.open(pdf_path)
        full_text = ""
        for page in doc:
            text = page.get_text("text")
            # [PT] Limpeza básica de quebras de linha e hifenizações para não quebrar a tradução do Azure
            text = re.sub(r'-\n', '', text)
            full_text += text + "\n"
        return full_text.strip()
    except Exception as e:
        print(f"[Erro da Kognos] Falha ao processar arquivo PDF em {pdf_path}: {e}")
        return ""

def load_text_file(txt_path: str) -> str:
    """Lê um arquivo de texto comum do chão de fábrica."""
    try:
        with open(txt_path, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"[Erro da Kognos] Falha ao ler arquivo de texto: {e}")
        return ""
