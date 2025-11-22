# 🧠 Worklife IA – Global Solution FIAP 2025  
### Inteligência Artificial & Chatbot

Este repositório contém a parte de **Inteligência Artificial & Chatbot** do projeto **Worklife – Global Solution FIAP 2025**.  
Foram desenvolvidos dois modelos de Machine Learning (Classificação e Regressão) e uma API REST para consumo dessas predições.

⚠ **Observação importante:**  
Todos os dados utilizados para treinamento dos modelos são **fictícios e gerados sinteticamente**, conforme requisito da disciplina.

---

## 📌 Sobre o Projeto

A solução implementa:

- **Modelo de Classificação de Humor**  
  Prediz se o humor do usuário é *positivo*, *neutro* ou *negativo*, baseado em:
  - Nota de humor (1 a 5)
  - Texto descritivo (ex.: “exausta”, “animada”)

- **Modelo de Regressão de Estresse**  
  Estima um score de estresse (0 a 100), considerando:
  - Horas em reuniões  
  - Horas de foco  
  - Quantidade de tarefas  
  - Horário da primeira reunião  

- **API Flask**  
  Expõe endpoints REST para consumir os dois modelos e gerar recomendações automáticas.

---

## 🗂 Estrutura do Repositório

```
worklife-ia/
│
├── api/
│   └── app.py                     # API Flask
│
├── data/
│   ├── mood_data.csv              # Dados sintéticos - humor
│   └── stress_data.csv            # Dados sintéticos - estresse
│
├── models/
│   ├── mood_model.pkl             # Modelo de humor
│   ├── mood_vectorizer.pkl        # Vetorizador TF-IDF
│   └── stress_model.pkl           # Modelo de estresse
│
├── notebooks/
│   ├── 01_mood_classification.ipynb
│   └── 02_stress_regression.ipynb
│
├── integrantes.txt
└── requirements.txt
```

---

## 🤖 Modelos de IA

### 1) Classificação de Humor  
- Algoritmo: `LogisticRegression`  
- Pré-processamento: `TfidfVectorizer`  
- Arquivos:
  - `models/mood_model.pkl`
  - `models/mood_vectorizer.pkl`

### 2) Regressão de Estresse  
- Algoritmo: `RandomForestRegressor`  
- Arquivo:  
  - `models/stress_model.pkl`

Os dois modelos foram treinados em notebooks dedicados:
- `01_mood_classification.ipynb`  
- `02_stress_regression.ipynb`  

Cada notebook contém:
- Geração de dados sintéticos  
- Limpeza e preparação  
- Treinamento  
- Avaliação (métricas)  
- Exportação do modelo  

---

## 🌐 API REST (Flask)

Arquivo principal:
```
api/app.py
```

### Endpoints

| Rota | Método | Descrição |
|------|--------|-----------|
| `/` | GET | Página inicial (status da API) |
| `/predict/mood` | POST | Predição do humor |
| `/predict/stress` | POST | Predição do estresse |
| `/suggestions` | POST | Predição + recomendações automáticas |

---

## ▶️ Como Rodar

### 1. Criar ambiente virtual
```bash
python -m venv venv
```

### 2. Ativar o ambiente
Windows:
```bash
venv\Scripts\activate
```

### 3. Instalar dependências
```bash
pip install -r requirements.txt
```

### 4. Executar a API
```bash
cd api
python app.py
```

A API ficará disponível em:

```
http://127.0.0.1:5000
```

---

## 🧪 Exemplos de Teste (Insomnia/Postman)

### Humor:
POST → `/predict/mood`
```json
{
  "text": "muito cansada",
  "score": 2
}
```

### Estresse:
POST → `/predict/stress`
```json
{
  "hours_meetings": 5,
  "hours_focus": 1,
  "num_tasks": 10,
  "first_meeting_hour": 8
}
```

### Sugestões:
POST → `/suggestions`
```json
{
  "mood_text": "exausta",
  "mood_score": 2,
  "hours_meetings": 5,
  "hours_focus": 1,
  "num_tasks": 10,
  "first_meeting_hour": 8
}
```

---

## 👨‍🎓 Requisitos da Disciplina (FIAP)

Todos os itens pedidos pela avaliação foram implementados:

- Dados utilizados no treinamento (`.csv`)
- Dois notebooks `.ipynb`
- Modelos treinados exportados (`.pkl`)
- API REST em Flask (`.py`)
- Arquivo `integrantes.txt`

---

## 👥 Integrantes

Veja o arquivo:

```
integrantes.txt
```
