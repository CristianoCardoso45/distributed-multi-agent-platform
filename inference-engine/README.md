# Inference Engine (LLM + Vector Store)

Este módulo agrupa a infraestrutura de IA: modelos de linguagem e memória vetorial.

## Serviços

- **Ollama**: Motor de inferência para LLMs (Llama 3, DeepSeek Coder, etc.)
- **Qdrant**: Banco de dados vetorial para memória de longo prazo e busca semântica

## Como Rodar Isoladamente

```bash
docker compose up -d
```

## Modelos Necessários

Na primeira execução, você precisa baixar os modelos LLM:

```bash
# Modelo geral (conversas)
docker exec -it ollama ollama pull llama3:8b

# Modelo de código (tech/programming)
docker exec -it ollama ollama pull deepseek-coder-v2:16b

# Modelo de embeddings (memória vetorial)
docker exec -it ollama ollama pull nomic-embed-text
```

**Tempo estimado de download:** ~15-20 min (dependendo da conexão).

## Configuração

- **Ollama**: Porta **11434**
- **Qdrant**: Porta **6333**
- Certifique-se de que a rede `ia-network` foi criada antes de iniciar.
