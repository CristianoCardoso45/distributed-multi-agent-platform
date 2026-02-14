# Web Portal (Open WebUI)

Interface gráfica amigável para interagir com os modelos de IA e gerenciar conversas.

## Serviços

- **Open WebUI**: Frontend moderno compatível com API do Ollama.

## Como Rodar Isoladamente

```bash
docker compose up -d
```

## Configuração

- Aceita na porta definida em `.env` (Padrão: **3000**).
- Conecta-se automaticamente ao serviço `ollama` via rede `ia-network`.
