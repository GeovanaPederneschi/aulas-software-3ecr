# =============================================================================
# EXERCÍCIO DA AULA 07: DIAGRAMA DE SEQUÊNCIA
# Foco: Mensagens entre objetos — Transferência no App Nubank
# Participantes: AppNubank → ServidorNubank → BancoDeDados
# =============================================================================

class BancoDeDados:
    def __init__(self):
        self.saldos = {"user_123": 500.0}

    def verificar_saldo(self, user_id: str) -> float:
        # Mensagem de retorno: saldo atual do usuário
        return self.saldos.get(user_id, 0.0)

    def debitar(self, user_id: str, valor: float) -> bool:
        # Mensagem síncrona com retorno booleano
        if self.saldos.get(user_id, 0.0) >= valor:
            self.saldos[user_id] -= valor
            return True
        return False


class ServidorNubank:
    def __init__(self):
        self.banco = BancoDeDados()

    def processar_transferencia(self, user_id: str, valor: float) -> dict:
        # Implementação do fragmento [alt] do diagrama de sequência
        # [alt] saldo suficiente → debita e retorna aprovado
        # [else] saldo insuficiente → retorna recusado
        if self.banco.debitar(user_id, valor):
            saldo_restante = self.banco.verificar_saldo(user_id)
            return {"status": "aprovado", "saldo_restante": saldo_restante}
        else:
            return {"status": "recusado", "motivo": "saldo insuficiente"}


class AppNubank:
    def __init__(self):
        self.servidor = ServidorNubank()

    def transferir(self, user_id: str, valor: float):
        # Início da linha de vida no diagrama de sequência
        print(f"[APP] Iniciando transferência de R$ {valor:.2f}...")
        resultado = self.servidor.processar_transferencia(user_id, valor)

        # Mensagem de retorno ao ator (Usuário)
        if resultado["status"] == "aprovado":
            print(f"[APP] Transferência aprovada! Saldo: R$ {resultado['saldo_restante']:.2f}")
        else:
            print(f"[APP] Transferência recusada: {resultado['motivo']}")


if __name__ == "__main__":
    app = AppNubank()

    print("=== Teste 1: Transferência dentro do saldo ===")
    app.transferir("user_123", 200.0)

    print("\n=== Teste 2: Transferência acima do saldo ===")
    app.transferir("user_123", 500.0)

    print("\n=== Teste 3: Múltiplas transferências ===")
    app.transferir("user_123", 100.0)
    app.transferir("user_123", 250.0)
