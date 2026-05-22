# 🔐 Fingerprint Matching System

Sistema de comparação de impressões digitais desenvolvido em Python utilizando técnicas de Visão Computacional e biometria.

---

## 📌 Descrição

Este projeto realiza a identificação e comparação de impressões digitais utilizando processamento de imagens com OpenCV.

O sistema recebe uma impressão digital alterada e compara com uma base de dados contendo impressões digitais reais, buscando encontrar a correspondência com maior similaridade.

O projeto foi desenvolvido com foco em:

- Segurança da Informação
- Biometria
- Visão Computacional
- Reconhecimento de padrões
- Processamento de Imagens

---

## 🛠️ Tecnologias Utilizadas

- Python
- OpenCV
- SIFT (Scale-Invariant Feature Transform)
- FLANN Matcher

---

## ⚙️ Funcionamento

O sistema:

1. Carrega uma impressão digital para análise
2. Percorre a base de dados SOCOFing
3. Extrai pontos-chave da imagem usando SIFT
4. Compara os descritores utilizando FLANN Matcher
5. Calcula um score de similaridade
6. Retorna a melhor correspondência encontrada

---

## 📂 Base de Dados

Foi utilizada a base de dados:

### SOCOFing

SOCOFing é uma base de impressões digitais amplamente utilizada em pesquisas acadêmicas e projetos de biometria.

Ela contém:

- Impressões digitais reais
- Impressões digitais alteradas
- Diferentes níveis de alteração

---

## ▶️ Instalação

Clone o repositório:

```bash
git clone https://github.com/Henrique-InfoSec/fingerprint-matching.git
```

Entre na pasta do projeto:

```bash
cd fingerprint-matching
```

Instale as dependências:

```bash
pip install opencv-python
```

---

## ▶️ Execução

Execute o projeto:

```bash
python main.py
```

---

## 📸 Exemplo de Resultado

Saída no terminal:

```bash
BEST MATCH: 150__M_Right_index_finger.BMP
SCORE: 87.42
```

Resultado visual da comparação:

![Resultado](images/resultado.png)

---

## 📚 Objetivo do Projeto

Este projeto foi desenvolvido para fins de estudo e aprendizado nas áreas de:

- Segurança da Informação
- Visão Computacional
- Reconhecimento Biométrico
- Processamento de Imagens

---

## 👨‍💻 Autor

Henrique Cardozo

Estudante de Segurança da Informação