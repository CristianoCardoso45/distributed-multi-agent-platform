# Core API (Context Service)

O "cérebro" da plataforma. Uma API Python robusta seguindo princípios de **Clean Architecture** e **DDD**.

## Responsabilidades

- **Roteamento Inteligente**: Seleciona automaticamente entre Llama 3 (conversas gerais) e DeepSeek Coder (código/tech) baseado em palavras-chave.
- **Memória de Longo Prazo**: Armazena e recupera contexto histórico do usuário via embeddings no Qdrant.
- **Persona Adaptativa**: Ajusta o tom e expertise do assistente baseado no perfil do usuário (ex: Engenheiro vs Policial).
- **Gestão de Usuários**: Persiste dados relacionais (nome, email) no PostgreSQL com **UUID v7** para segurança distribuída.

## Funcionalidades

### Endpoint `/chat`

Processa mensagens do usuário com contexto inteligente.

**Request:**

```json
{
  "message": "Como implementar cache em Python?",
  "user_id": "019c5df2-5142-7552-9ece-c173235bd3eb"
}
```

**Response:**

```json
{
  "response": "Cristiano, para cache em Python você pode usar...",
  "model_used": "deepseek-coder-v2:16b"
}
```

### Endpoint `/health`

Health check para orquestradores (Docker/K8s).

## Stack Tecnológica

- **Linguagem**: Python 3.13+
- **Framework**: FastAPI
- **Banco Relacional**: PostgreSQL 15
- **ORM**: SQLAlchemy
- **IA/LangChain**: Integração com Ollama e Qdrant.

## Estrutura do Projeto

```text
src/
├── application/   # Casos de uso e serviços
├── domain/        # Modelos e regras de negócio
├── infrastructure/# Implementações concretas (DB, AI)
├── presentation/  # Camada de API (Rotas)
└── core/          # Configurações
```

## Como Rodar Isoladamente

```bash
docker compose up -d
```

Isso subirá a API na porta **8000** e sua instância dedicada do PostgreSQL na porta **5432**.
