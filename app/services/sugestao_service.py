"""
Serviço de sugestão inteligente de categoria e prioridade.
Usa regras baseadas em palavras-chave. Preparado para futura integração com OpenAI.
"""
from app.models.demanda import CategoriaEnum, PrioridadeEnum

REGRAS_CATEGORIA = {
    CategoriaEnum.BUG: ["bug", "erro", "falha", "crash", "quebrou", "não funciona", "defeito", "problema"],
    CategoriaEnum.FEATURE: ["nova funcionalidade", "feature", "implementar", "criar", "adicionar", "novo"],
    CategoriaEnum.MELHORIA: ["melhorar", "otimizar", "refatorar", "performance", "ajustar", "aprimorar"],
    CategoriaEnum.SUPORTE: ["dúvida", "ajuda", "suporte", "como fazer", "orientação", "treinamento"],
    CategoriaEnum.INFRAESTRUTURA: ["servidor", "deploy", "infraestrutura", "banco de dados", "devops", "ci/cd"],
    CategoriaEnum.DOCUMENTACAO: ["documentação", "readme", "docs", "manual", "wiki", "guia"],
}

REGRAS_PRIORIDADE = {
    PrioridadeEnum.CRITICA: ["urgente", "crítico", "produção caiu", "bloqueante", "emergência", "imediato"],
    PrioridadeEnum.ALTA: ["importante", "alta prioridade", "impacto grande", "cliente reclamando", "prazo curto"],
    PrioridadeEnum.MEDIA: ["normal", "médio", "quando possível", "backlog"],
    PrioridadeEnum.BAIXA: ["baixa", "pode esperar", "nice to have", "futuro", "sem pressa"],
}

def sugerir_categoria_prioridade(texto: str) -> dict:
    texto_lower = texto.lower()

    categoria = CategoriaEnum.FEATURE
    for cat, palavras in REGRAS_CATEGORIA.items():
        if any(p in texto_lower for p in palavras):
            categoria = cat
            break

    prioridade = PrioridadeEnum.MEDIA
    for pri, palavras in REGRAS_PRIORIDADE.items():
        if any(p in texto_lower for p in palavras):
            prioridade = pri
            break

    return {
        "categoria_sugerida": categoria,
        "prioridade_sugerida": prioridade,
        "confianca": "regras_baseadas_em_texto",
    }

# TODO: Futura integração com OpenAI
# async def sugerir_com_ia(texto: str) -> dict:
#     import openai
#     response = await openai.ChatCompletion.acreate(
#         model="gpt-3.5-turbo",
#         messages=[{"role": "system", "content": "..."}, {"role": "user", "content": texto}]
#     )
#     return parse_response(response)
