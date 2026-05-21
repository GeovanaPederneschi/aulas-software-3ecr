# =============================================================================
# EXERCÍCIO DA AULA 06: DIAGRAMA DE ATIVIDADES
# Tema: Cadastro e Aprovação de Usuário num App
# Foco: Fluxo de Processo, Decisões e Swimlanes (Usuário / Sistema)
# =============================================================================

def cadastro_usuario(email: str, senha: str, email_ja_existe: bool, confirmou_email: bool) -> str:
    print(f"--- [Início] Processo de Cadastro ---")

    # Nó de Decisão: E-mail válido? (Swimlane: Sistema)
    if "@" not in email or "." not in email:
        print("[Decisão] E-mail inválido!")
        return "Falha: e-mail inválido"
    print(f"[Decisão] E-mail válido: {email}")

    # Nó de Decisão: Já cadastrado? (Swimlane: Sistema)
    if email_ja_existe:
        print("[Decisão] E-mail já cadastrado!")
        return "Falha: e-mail já cadastrado"
    print("[Decisão] E-mail disponível.")

    # Atividade: Criar conta (Swimlane: Sistema)
    print(f"[Atividade] Criando conta para: {email}")

    # Atividade: Enviar e-mail de confirmação (Swimlane: Sistema)
    print("[Atividade] E-mail de confirmação enviado.")

    # Atividade: Aguardar confirmação (Swimlane: Usuário)
    if not confirmou_email:
        print("[Atividade] Prazo de confirmação expirado.")
        return "Falha: e-mail não confirmado — cadastro expirado"

    print("[Atividade] E-mail confirmado! Acesso liberado.")
    print("--- [Fim] Cadastro concluído com Sucesso! ---")
    return "Sucesso: conta criada e acesso liberado"


if __name__ == "__main__":
    print("TESTE 1: Cadastro bem-sucedido")
    print(cadastro_usuario("joao@email.com", "senha123", False, True))

    print("\nTESTE 2: E-mail inválido")
    print(cadastro_usuario("email-invalido", "senha123", False, True))

    print("\nTESTE 3: E-mail já cadastrado")
    print(cadastro_usuario("joao@email.com", "senha123", True, True))
