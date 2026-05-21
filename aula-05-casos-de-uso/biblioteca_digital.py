# =============================================================================
# EXERCÍCIO DA AULA 05: UML E DIAGRAMAS DE CASOS DE USO
# Sistema de Biblioteca Digital — tipo Kindle Unlimited
# Foco: Atores, Casos de Uso e Relacionamentos <<include>> e <<extend>>
# =============================================================================

catalogo = [
    {"titulo": "Clean Code", "autor": "Robert C. Martin", "disponivel": True},
    {"titulo": "The Pragmatic Programmer", "autor": "Hunt & Thomas", "disponivel": True},
    {"titulo": "Design Patterns", "autor": "Gang of Four", "disponivel": True},
]
emprestimos = []

# =============================================================================
# UC-01: LISTAR CATÁLOGO
# Ator: Leitor
# =============================================================================
print("Catálogo disponível:")
for livro in catalogo:
    status = "[OK]" if livro["disponivel"] else "[X]"
    print(f"  {status} {livro['titulo']} — {livro['autor']}")

# =============================================================================
# UC-02: BUSCAR LIVRO
# Ator: Leitor
# Pré-condição: catálogo não vazio
# =============================================================================
print("\nBuscando livro...")
busca = "clean"
for livro in catalogo:
    if busca.lower() in livro["titulo"].lower():
        print(f"  Encontrado: {livro['titulo']} — {livro['autor']}")

# =============================================================================
# UC-03: EMPRESTAR LIVRO
# Ator: Leitor
# <<include>> Verificar Disponibilidade — sempre acontece antes do empréstimo
# =============================================================================
print("\nEmpréstimo:")
leitor = "Ana Silva"
titulo = "Clean Code"

livro_encontrado = None
for livro in catalogo:
    if livro["titulo"] == titulo:
        livro_encontrado = livro
        break

if livro_encontrado is None:
    print(f"  Livro '{titulo}' não encontrado no catálogo.")
elif not livro_encontrado["disponivel"]:
    print(f"  '{titulo}' já está emprestado!")
else:
    livro_encontrado["disponivel"] = False
    emprestimos.append({"leitor": leitor, "livro": titulo})
    print(f"  '{titulo}' emprestado para {leitor}!")

# =============================================================================
# UC-04: DEVOLVER LIVRO
# Ator: Leitor
# <<extend>> Aplicar Multa — ocorre apenas se houver atraso (condição específica)
# =============================================================================
print("\nDevolução:")
leitor_devolvendo = "Ana Silva"
titulo_devolvendo = "Clean Code"
houve_atraso = False

registro = None
for emp in emprestimos:
    if emp["leitor"] == leitor_devolvendo and emp["livro"] == titulo_devolvendo:
        registro = emp
        break

if registro is None:
    print(f"  Nenhum empréstimo encontrado para '{titulo_devolvendo}'.")
else:
    for livro in catalogo:
        if livro["titulo"] == titulo_devolvendo:
            livro["disponivel"] = True
            break
    emprestimos.remove(registro)
    print(f"  '{titulo_devolvendo}' devolvido por {leitor_devolvendo}!")

    if houve_atraso:
        print("  [EXTEND] Multa aplicada por atraso na devolução.")

# Estado final
print("\nCatálogo após operações:")
for livro in catalogo:
    status = "[OK]" if livro["disponivel"] else "[X]"
    print(f"  {status} {livro['titulo']}")
print(f"\nEmpréstimos ativos: {emprestimos}")
