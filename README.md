# Local AI Platform (Arquitetura Distribuída)

Bem-vindo à plataforma de IA Generativa local, modular e distribuída.
Este projeto foi desenhado para ser escalável, utilizando microsserviços e práticas de Clean Architecture.

## 🏗️ Estrutura do Projeto

O sistema é dividido em 3 módulos independentes:

1. **[Core API](./core-api)**: O backend em Python/FastAPI. Gerencia a lógica de negócios, memória e usuários. Possui seu próprio banco PostgreSQL.
2. **[Inference Engine](./inference-engine)**: Infraestrutura de IA (Ollama + Qdrant) para LLMs e memória vetorial.
3. **[Web Portal](./web-portal)**: Interface visual (Open WebUI) para interação humana.

## ✨ Principais Funcionalidades

- 🧠 **Memória Persistente**: Contextualização automática via embeddings (Qdrant)
- 🎯 **Roteamento Inteligente**: Escolha automática entre modelos general-purpose e especializados
- 🦎 **Persona Adaptativa**: O assistente ajusta tom e expertise baseado no perfil do usuário
- 🏗️ **Clean Architecture**: Desacoplamento total entre domínio, aplicação e infraestrutura

## 🚀 Como Rodar (Desenvolvimento)

Para facilitar o desenvolvimento, existe um orquestrador na raiz que sobe todos os módulos de uma vez.

### Pré-requisitos

- Docker e Docker Compose instalados.
- Rede configurada: `docker network create ia-network`

### Passo a Passo

1. Configure as variáveis de ambiente no arquivo `.env` (opcional, já vem com padrões).
2. Inicie todo o ecossistema:

    ```bash
    docker compose up -d
    ```

3. **Baixe os modelos LLM necessários** (primeira execução):

    ```bash
    docker exec -it ollama ollama pull llama3:8b
    docker exec -it ollama ollama pull deepseek-coder-v2:16b
    docker exec -it ollama ollama pull nomic-embed-text
    ```

4. Acesse:
    - **API Docs**: [http://localhost:8000/docs](http://localhost:8000/docs)
    - **Web Portal**: [http://localhost:3000](http://localhost:3000)

## 🔧 Manutenção

Como cada pasta é um projeto independente, você pode parar, reconstruir ou escalar cada serviço individualmente entrando em sua respectiva pasta e usando comandos docker padrão.

---
**Desenvolvido com Clean Architecture e DDD.**
