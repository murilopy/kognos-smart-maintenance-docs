# 🏭 Kognos Smart Maintenance Docs

[![Python Badge](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Azure](https://img.shields.io/badge/Azure-Cognitive%20Services-0089D6?logo=microsoft-azure&logoColor=white)](https://azure.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **[PT-BR]** Pipeline industrial automatizado para processamento, tradução e sumarização heurística de manuais técnicos. 
> Integrado aos serviços cognitivos nativos da Microsoft Azure (Desafio Azure AI-102 DIO).

**Kognos Smart Maintenance Docs** is an enterprise-grade industrial pipeline designed to process, translate, and heuristically summarize complex technical machinery manuals (`.txt`, `.pdf`) into actionable diagnostic insights for the shop floor. Powered natively by Microsoft Azure Cognitive Services.

---

## 📑 Table of Contents

- [Features](#-features)
- [Architecture](#-architecture)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Author](#-author)

---

## ✨ Features

- **Document Ingestion**: Seamlessly extracts text from complex technical PDFs and text files using `PyMuPDF`.
- **High-Fidelity Translation**: Leverages **Azure AI Translator** to accurately translate technical jargon from global manuals (e.g., German, Chinese, English) to the target language.
- **Contextual Intelligence**: Uses **Azure OpenAI (GPT-4)** to act as a semantic search engine, generating actionable maintenance "Cheat Sheets" and troubleshooting guides.
- **Enterprise Security**: Strict environment variable management for API keys, ensuring zero credential leakage.

## 📸 Dashboard Industrial (Demonstração)

Veja o Kognos Smart Maintenance em ação: processamento nativo e painel de diagnóstico inteligente.

<img src="assets/image.png" alt="Kognos Smart Maintenance Dashboard" width="800"/>

## 🏗 Architecture

The architecture was designed using Clean Code principles, decoupling the orchestration layer, cloud infrastructure configurations, and data parsing utilities.

1. **Ingestion Layer**: `src/utils.py` handles parsing robust PDF assets from `samples/input/`.
2. **Translation Layer**: `src/azure_config.py` interfaces with Azure Translator (F0/S0 tier).
3. **Intelligence Layer**: Aggregated translated text is analyzed by Azure OpenAI to output a final intelligence asset in `samples/output/`.

## ⚙️ Prerequisites

- **Python**: `3.8` or higher
- **Microsoft Azure Account* (For Evaluators/Reviewers)**:
  - Active **Azure AI Translator** resource 
  - Active **Azure OpenAI** resource. *Important: You must create a model deployment named exactly `gpt-4o-mini` using the `gpt-4o-mini` model for the Intelligence pipeline to work.*

## 🚀 Installation

1. **Clone the repository**:
   ```bash
   git clone git@github.com:murilopy/kognos-smart-maintenance-docs.git
   cd kognos-smart-maintenance-docs
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   
   # Linux / macOS
   source venv/bin/activate  
   
   # Windows
   venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Configuration**:
   Copy the example environment file and insert your Azure Secure API Keys.
   ```bash
   cp .env.example .env
   ```

## 🛠 Usage

### 💻 Opção 1: Interface Gráfica (Recomendado)

O projeto possui um portal interativo feito em Streamlit para uso fácil:
```bash
streamlit run src/web_app.py
```
Acesse `http://localhost:8501` no seu navegador, faça o upload do seu `.pdf` ou `.txt` e acompanhe a tradução e sumarização em tempo real.

### ⚙️ Opção 2: CLI (Terminal)

Coloque seus manuais na pasta `samples/input/` no formato `PDF` (ou TXT) e execute a orquestração via CLI:

```bash
python src/app.py
```

Check the `samples/output/` directory for the processed, translated, and summarized manuals ready for the shop floor technicians.

---

## 📂 Project Structure

```text
kognos-smart-maintenance-docs/
├── src/
│   ├── app.py             # Pipeline Orchestrator
│   ├── azure_config.py    # Azure Integration Abstraction
│   └── utils.py           # Parsing Tools & Helpers
├── samples/
│   ├── input/             # Raw technical manuals
│   └── output/            # Processed diagnostic cheat sheets
├── .env.example           # Example environment variables
├── .gitignore             # Git security policies
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

## 🤝 Como Fazer o Fork e Contribuir (For Reviewers & Devs)

Quer testar a arquitetura deste projeto ou adaptá-la para sua própria frota industrial? Siga os passos:

1. Faça o **Fork** deste repositório usando o botão no topo da página.
2. Clone o seu fork na sua máquina local:
   ```bash
   git clone https://github.com/SEU_USUARIO/kognos-smart-maintenance-docs.git
   ```
3. Crie uma branch para explorar suas modificações: `git checkout -b feature/minha-melhoria-industrial`
4. Configure as chaves do Microsoft Azure no `.env` (Siga o modelo `.env.example`).
5. Faça o commit (`git commit -m 'feat: Adicionando novo sensor ao checklist'`) e faça o Push (`git push origin feature/minha-melhoria-industrial`).
6. Abra um Pull Request!

---

## 👨‍💻 Author

Developed by **Murilo Silva**  
*Software Engineer @ Kognos*

- **Email**: [murilo@kognos.com.br](mailto:murilo@kognos.com.br)
- **WhatsApp/Phone**: +55 44 9113-5400
- **GitHub**: [@murilopy](https://github.com/murilopy)

---
*This project was developed as part of the Azure AI-102 DIO Challenge.*
