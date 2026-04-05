from app.services.sugestao_service import sugerir_categoria_prioridade

def test_sugestao_bug():
    result = sugerir_categoria_prioridade("Tem um erro no login que causa crash")
    assert result["categoria_sugerida"].value == "Bug"

def test_sugestao_critica():
    result = sugerir_categoria_prioridade("Urgente: produção caiu")
    assert result["prioridade_sugerida"].value == "Crítica"

def test_sugestao_documentacao():
    result = sugerir_categoria_prioridade("Precisamos atualizar a documentação")
    assert result["categoria_sugerida"].value == "Documentação"
