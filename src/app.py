import os
import glob
import uuid
import requests
from openai import AzureOpenAI

from azure_config import AzureCognitiveConfig
from utils import extract_text_from_pdf, load_text_file

def kognos_translate_manual(text: str, target_lang: str = "pt") -> tuple:
    """
    #[PT] Envia o texto bruto do manual para o Azure Translator F0
    """
    path = '/translate?api-version=3.0'
    endpoint = AzureCognitiveConfig.TRANSLATOR_ENDPOINT.rstrip('/') + path
    
    headers = {
        'Ocp-Apim-Subscription-Key': AzureCognitiveConfig.TRANSLATOR_KEY,
        'Ocp-Apim-Subscription-Region': AzureCognitiveConfig.TRANSLATOR_REGION,
        'Content-type': 'application/json',
        'X-ClientTraceId': str(uuid.uuid4())
    }
    
    body = [{'text': text}]
    
    try:
        response = requests.post(endpoint, params={'to': target_lang}, headers=headers, json=body)
        response.raise_for_status()
        result = response.json()
        translated_text = result[0]['translations'][0]['text']
        detected_language = result[0].get('detectedLanguage', {}).get('language', 'Desconhecido')
        return translated_text, detected_language
    except Exception as e:
        print(f"[Erro Interno da Kognos] Falha ao traduzir trecho do manual: {e}")
        return text, "Desconhecido"

def kognos_generate_maintenance_insights(translated_text: str) -> str:
    """
    #[PT] Consulta o OpenAI para montar um cheat sheet focado em diagnósticos do chão de fábrica
    """
    client = AzureOpenAI(
        azure_endpoint=AzureCognitiveConfig.OPENAI_ENDPOINT, 
        api_key=AzureCognitiveConfig.OPENAI_KEY,  
        api_version="2024-02-15-preview"
    )
    
    system_prompt = "Você é um engenheiro de manutenção sênior da Kognos. Ajude o técnico do chão de fábrica a diagnosticar o equipamento com base neste manual. Mantenha símbolos especiais (como ∇, ☺, etc) intactos e, se pertinente, explique o que eles significam no contexto da manutenção."
    user_prompt = f"Gere um diagnóstico de falhas em tópicos e um Cheat Sheet de manutenção baseado no texto traduzido abaixo:\n\n{translated_text}"
    
    try:
        response = client.chat.completions.create(
            model=AzureCognitiveConfig.OPENAI_DEPLOYMENT_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3, # [PT] Respostas mais determinísticas para segurança na manutenção
            max_tokens=1000
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"[Erro Interno da Kognos] Falha ao consultar inteligência: {e}")
        return "Resumo de manutenção indisponível no momento."

def run_kognos_pipeline():
    """
    #[PT] Orquestra o pipeline industrial da Kognos
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_dir = os.path.join(base_dir, 'samples', 'input')
    output_dir = os.path.join(base_dir, 'samples', 'output')
    
    # [PT] Garante que a estrutura local de diretórios do Kognos Pipeline exista
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)
    
    files_to_process = glob.glob(os.path.join(input_dir, '*.*'))
    valid_extensions = ['.pdf', '.txt']
    
    for manual_path in files_to_process:
        ext = os.path.splitext(manual_path)[1].lower()
        if ext not in valid_extensions:
            continue
            
        print(f"[Kognos] Iniciando ingestão do ativo: {os.path.basename(manual_path)}")
        
        # 1. Extração
        if ext == '.pdf':
            raw_text = extract_text_from_pdf(manual_path)
        else:
            raw_text = load_text_file(manual_path)
            
        if not raw_text:
            print(f"[Kognos] Erro ou documento vazio: {os.path.basename(manual_path)}")
            continue
            
        # 2. Tradução
        print(f"[Kognos] Traduzindo ativo via Microsoft Azure Cognitive Services...")
        translated_content, detected_lang = kognos_translate_manual(raw_text)
        print(f"[Kognos] Idioma original detectado automaticamente: {detected_lang.upper()}")
        
        # 3. Inteligência Contextual
        print(f"[Kognos] Gerando cheat sheet de diagnóstico para a equipe de chão de fábrica...")
        maintenance_summary = kognos_generate_maintenance_insights(translated_content)
        
        # 4. Output
        base_name = os.path.basename(manual_path)
        name_without_ext = os.path.splitext(base_name)[0]
        output_file = os.path.join(output_dir, f"{name_without_ext}_kognos_processed.txt")
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("====== KOGNOS: TEXTO TRADUZIDO (PT-BR) ======\n")
            f.write(translated_content)
            f.write("\n\n====== KOGNOS: DIAGNÓSTICO DO EQUIPAMENTO ======\n")
            f.write(maintenance_summary)
            
        print(f"[Kognos] Processamento concluído com sucesso. Ativo gerado em: {output_file}\n")

if __name__ == "__main__":
    run_kognos_pipeline()
