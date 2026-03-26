# 🚁 Drone Inventory Management System

Sistema de gerenciamento de estoque utilizando **drone + leitura de QR Code + visão computacional**, integrado com API e arquitetura moderna.

---

## 📌 Sobre o Projeto

Este projeto tem como objetivo desenvolver uma solução inteligente para **inventário logístico automatizado**, utilizando um drone que realiza a leitura de QR Codes em tempo real.

A leitura é processada por visão computacional e enviada para uma API, que registra e gerencia os dados do estoque.

---

## 🧠 Arquitetura do Sistema

```text
Drone / Celular (Stream de vídeo)
        ↓
Python + OpenCV (Leitura QR Code)
        ↓
API Node.js + Express
        ↓
Banco de Dados
        ↓
Front-end (Dashboard)
```

---

## ⚙️ Tecnologias Utilizadas

### Backend (API)

* Node.js
* Express
* Nodemon
* CORS

### Visão Computacional

* Python 3
* OpenCV
* Requests

### Front-end (futuro)

* HTML
* CSS
* JavaScript

### Outros

* HTTP REST API
* QR Code
* Streaming de vídeo

---

## 📁 Estrutura do Projeto

```bash
projeto-drone/
│
├── api-node/
│   ├── server.js
│   ├── package.json
│   ├── node_modules/
│
├── vision-python/
│   ├── main.py
│
└── front-end/ (em desenvolvimento)
```

---

## 🚀 Como Executar o Projeto

### 🔹 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd projeto-drone
```

---

### 🔹 2. Rodar a API (Node.js)

```bash
cd api-node
npm install
npm run dev
```

A API ficará disponível em:

```
http://localhost:3000
```

---

### 🔹 3. Rodar o módulo de visão computacional (Python)

```bash
cd vision-python
pip install opencv-python requests
py main.py
```

---

## 📡 Funcionamento

1. O drone transmite vídeo para o celular
2. O celular gera um stream de vídeo
3. O Python captura esse stream
4. O OpenCV detecta e decodifica QR Codes
5. Os dados são enviados via HTTP para a API
6. A API processa e registra as informações

---

## 📦 Exemplo de Dados Enviados

```json
{
  "codigo": "P001",
  "local": "A3-05",
  "acao": "entrada",
  "timestamp": "2026-03-25T21:00:00"
}
```

---

## 🎯 Objetivo do Projeto

* Automatizar inventários logísticos
* Reduzir erros humanos
* Aumentar velocidade de conferência
* Utilizar tecnologias modernas (IA + API + automação)

---

## 🔮 Próximos Passos

* Integração com banco de dados (MySQL ou MongoDB)
* Criação de dashboard web
* Mapa visual do estoque
* Histórico de movimentações
* Controle de divergências

---

## 👨‍💻 Autor

**Bernardo Soares Zacharias**

* Desenvolvedor em formação
* Foco em tecnologia, automação e logística

---

## 📄 Licença

Este projeto é para fins educacionais (TCC).
