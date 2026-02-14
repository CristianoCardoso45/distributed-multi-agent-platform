from langchain_community.chat_models import ChatOllama
from src.core.config import settings


class LLMClient:
    """
    Cliente para interação com modelos LLM via Ollama.
    """

    @staticmethod
    def get_llama() -> ChatOllama:
        """Retorna o modelo Llama para tarefas gerais."""
        return ChatOllama(
            model=settings.GENERAL_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=0.7,
        )

    @staticmethod
    def get_deepseek() -> ChatOllama:
        """Retorna o modelo DeepSeek para tarefas de código."""
        return ChatOllama(
            model=settings.CODER_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=0.2,
        )

    def choose_model(self, message: str) -> ChatOllama:
        """
        Seleciona o modelo adequado (Geral ou Coder) baseado no conteúdo da mensagem.

        Analisa palavras-chave na mensagem para determinar se é uma dúvida técnica
        que requer o modelo de código (DeepSeek) ou uma conversa geral (Llama).

        Args:
            message (str): O conteúdo da mensagem do usuário.

        Returns:
            ChatOllama: Instância do modelo configurado selecionado.
        """
        code_keywords = [
            "código",
            "python",
            "api",
            "erro",
            "bug",
            "refatorar",
            "classe",
            "função",
            "javascript",
            "typescript",
            "java",
            "sql",
        ]

        if any(word in message.lower() for word in code_keywords):
            return self.get_deepseek()

        return self.get_llama()
