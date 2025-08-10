# Automação com Python e SeleniumBase

Projeto de automação de navegação web utilizando **Python** e **SeleniumBase**, com foco em testes, scraping e interação automatizada com páginas.

## 🚀 Objetivo

Demonstrar a automação de tarefas no navegador de forma clara e eficiente, servindo como exemplo para estudos e aplicações práticas.

## 📂 Estrutura do Projeto

```
.
├── src/                # Scripts principais de automação
├── requirements.txt    # Dependências do projeto
├── README.md           # Documentação do projeto
└── .gitignore          # Arquivos e pastas ignorados no Git
```

## 🛠 Tecnologias Utilizadas

- Python 3.10+
- SeleniumBase
- Google Chrome / Chromium
- Virtualenv (opcional, mas recomendado)

## 🎥 Demonstração

<video src="assets/selenium-demo.mp4" controls width="720">
Seu navegador não suporta vídeo embutido. Baixe aqui:
</video>

[Baixar o vídeo](assets/selenium-demo.mp4)


> Caso o vídeo não carregue no GitHub, baixe o arquivo `demo.mp4` na pasta `demo` para visualizar localmente.

## 📦 Instalação

1. **Clone o repositório**

```bash
git clone https://github.com/FonteS-AI/automacao-seleniumbase.git
cd automacao-seleniumbase
```

2. **Crie um ambiente virtual (opcional)**

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate   # Windows
```

3. **Instale as dependências**

```bash
pip install -r requirements.txt
```

## ▶️ Como Executar

```bash
python src/main.py
```

Ou, para executar com **pytest**:

```bash
pytest src/test_example.py --html=report.html --dashboard
```

## 📄 Licença

Este projeto está sob a licença MIT. Sinta-se livre para utilizá-lo e adaptá-lo.

---

Desenvolvido com 💙 por **FonteS-AI**
