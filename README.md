# API de Tarefas

Uma API REST simples e intuitiva para gerenciamento de tarefas, construída com Flask.

## 📋 Descrição

Esta API permite criar, listar, atualizar e deletar tarefas. É ideal para aplicações que necessitam de um gerenciador de tarefas básico.

## 🚀 Como Iniciar

### Pré-requisitos

- Python 3.8+
- pip (gerenciador de pacotes do Python)

### Instalação

1. Clone ou extraia o repositório:
```bash
cd flask-api
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

### Execução

Para iniciar a API:
```bash
python api/app.py
```

A API estará disponível em `http://localhost:5000`

## 📚 Endpoints

### 1. Home
```
GET /
```
Retorna uma mensagem de boas-vindas.

**Resposta:**
```json
{
  "message": "Bem-vindo à API de Tarefas!"
}
```

### 2. Listar Todas as Tarefas
```
GET /tarefas
```
Retorna uma lista com todas as tarefas.

**Resposta (200):**
```json
[
  {
    "id": 1,
    "titulo": "Comprar leite",
    "concluida": false
  },
  {
    "id": 2,
    "titulo": "Fazer exercício",
    "concluida": true
  }
]
```

### 3. Obter Tarefa por ID
```
GET /tarefas/<id>
```
Retorna os detalhes de uma tarefa específica.

**Resposta (200):**
```json
{
  "id": 1,
  "titulo": "Comprar leite",
  "concluida": false
}
```

**Resposta (404):**
```json
{
  "error": "Tarefa não encontrada"
}
```

### 4. Criar Nova Tarefa
```
POST /tarefas
```
Cria uma nova tarefa.

**Body (obrigatório):**
```json
{
  "titulo": "Fazer compras"
}
```

**Resposta (201):**
```json
{
  "id": 1,
  "titulo": "Fazer compras",
  "concluida": false
}
```

**Resposta (400):**
```json
{
  "error": "O campo 'titulo' é obrigatório"
}
```

### 5. Atualizar Tarefa
```
PUT /tarefas/<id>
```
Atualiza uma tarefa existente.

**Body:**
```json
{
  "titulo": "Fazer compras no supermercado",
  "concluida": true
}
```

**Resposta (200):**
```json
{
  "id": 1,
  "titulo": "Fazer compras no supermercado",
  "concluida": true
}
```

**Resposta (404):**
```json
{
  "error": "Tarefa não encontrada"
}
```

### 6. Deletar Tarefa
```
DELETE /tarefas/<id>
```
Remove uma tarefa.

**Resposta (200):**
```json
{
  "message": "Tarefa deletada com sucesso!"
}
```

**Resposta (404):**
```json
{
  "error": "Tarefa não encontrada"
}
```

## 🧪 Testando a API

### Usando cURL

```bash
# Listar tarefas
curl http://localhost:5000/tarefas

# Criar tarefa
curl -X POST http://localhost:5000/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Minha tarefa"}'

# Obter tarefa específica
curl http://localhost:5000/tarefas/1

# Atualizar tarefa
curl -X PUT http://localhost:5000/tarefas/1 \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Tarefa atualizada","concluida":true}'

# Deletar tarefa
curl -X DELETE http://localhost:5000/tarefas/1
```

### Usando Postman ou Insomnia

1. Importe os endpoints da API
2. Teste cada endpoint com os exemplos de body fornecidos

## 📁 Estrutura do Projeto

```
flask-api/
├── api/
│   ├── app.py              # Aplicação principal
│   └── requirements.txt     # Dependências do projeto
├── venv/                    # Ambiente virtual
├── README.md               # Este arquivo
└── .gitignore             # Arquivos ignorados pelo Git
```

## ⚙️ Variáveis de Ambiente

Atualmente a API não utiliza variáveis de ambiente, mas você pode adicionar:
- `FLASK_ENV`: Define o ambiente (development/production)
- `FLASK_DEBUG`: Ativa o modo debug

## 🐛 Desenvolvimento

### Modo Debug

A API está configurada para rodar em modo debug por padrão. Para desabilitar, modifique a última linha de `app.py`:

```python
app.run(debug=False)  # Desativa o modo debug
```

## 📝 Notas Importantes

- As tarefas são armazenadas em memória e serão perdidas quando a API for reiniciada
- Para persistência de dados, considere usar um banco de dados como SQLite, PostgreSQL ou MongoDB
- O modo debug não deve ser usado em produção

## 🤝 Contribuições

Contribuições são bem-vindas! Abra uma issue ou pull request para sugerir melhorias.

## 📄 Licença

Este projeto está disponível sob a licença MIT.

## ✉️ Contato

Para dúvidas ou sugestões, abra uma issue no repositório.
