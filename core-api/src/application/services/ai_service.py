from fastapi import Depends
from sqlalchemy.orm import Session

from src.infrastructure.ai.llm_client import LLMClient
from src.application.services.memory_service import MemoryService
from src.application.services.user_service import UserService
from src.infrastructure.database.session import get_db


class AIService:
    """
    Serviço de orquestração de Inteligência Artificial.

    Responsável por integrar:
    - Roteamento de Modelos (LLMClient)
    - Memória de Longo Prazo (MemoryService)
    - Contexto do Usuário (UserService)
    """

    def __init__(self, db: Session = Depends(get_db)):
        self.llm_client = LLMClient()
        self.memory_service = MemoryService()
        self.user_service = UserService(db)

    def get_chat_response(self, message: str, user_id: str = "default_user") -> dict:
        """
        Gera uma resposta de chat usando roteamento e memória de longo prazo.
        Args:
            message (str): Mensagem do usuário.
            user_id (str): Identificador do usuário.
        Returns:
            dict: Dicionário contendo a resposta e o modelo utilizado.
        """
        user_name = None
        try:
            user = self.user_service.get_user_by_id(user_id)
            if user:
                user_name = user.name
        except Exception:
            pass

        # 1. Recupera memórias relevantes
        try:
            memories = self.memory_service.get_relevant_memories(message, user_id)
        except Exception:
            memories = []

        # 2. Constrói o contexto se houver memórias ou dados do usuário

        # Persona Dinâmica e Adaptável
        system_instruction = (
            "Você é um assistente inteligente e camaleônico.\n"
            "Diretrizes de Adaptação:\n"
            "1. ANALISE O CONTEXTO DO USUÁRIO: Use as memórias para identificar a profissão, expertise e interesses do usuário.\n"
            "2. ESPELHAMENTO: Se o usuário for técnico (ex: programador), use termos técnicos e seja profundo. Se for de outra área (ex: policial, médico), use analogias e linguagem adequada ao universo dele.\n"
            "3. DIRETO AO PONTO: Responda ao que foi perguntado sem meta-talk ('como assistente', 'eu sei que').\n"
            "4. Se não houver contexto suficiente, seja um assistente profissional, educado e neutro.\n"
        )

        context_parts = []

        if user_name:
            context_parts.append(f"CONTEXTO DO USUÁRIO: O nome dele é {user_name}.")
            system_instruction += f" Trate-o informalmente por {user_name}."

        if memories:
            context_parts.append(
                "CONTEXTO DE CONVERSAS ANTERIORES (USE PARA DAR CONTINUIDADE, NÃO PARA LISTAR FATOS):"
            )
            context_parts.extend([f"- {m}" for m in memories])

        context_str = "\n".join(context_parts)

        full_prompt = (
            f"{system_instruction}\n\n{context_str}\n\nUser Input: {message}\nResponse:"
        )

        # 3. Seleciona o modelo e invoca
        model = self.llm_client.choose_model(message)
        response = model.invoke(full_prompt)

        # 4. Avalia e salva memória
        self.memory_service.save_memory(message, user_id, category="user_input")
        self.memory_service.save_memory(
            response.content, user_id, category="ai_response"
        )

        return {"response": response.content, "model_used": model.model}
