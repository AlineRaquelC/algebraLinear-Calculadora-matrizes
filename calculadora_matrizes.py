"""
Calculadora de Matrizes
=======================
Operações suportadas:
  - Soma e subtração de matrizes
  - Multiplicação de matrizes (e por escalar)
  - Determinante
  - Matriz inversa
  - Solução de sistemas lineares (Ax = b)
"""

import numpy as np


# ──────────────────────────────────────────────
#  Entrada de dados
# ──────────────────────────────────────────────

def ler_matriz(nome: str) -> np.ndarray:
    """Lê uma matriz digitada pelo usuário, linha por linha."""
    print(f"\nDigite a matriz {nome}:")
    linhas = int(input("  Número de linhas   : "))
    colunas = int(input("  Número de colunas  : "))
    dados = []
    for i in range(linhas):
        while True:
            entrada = input(f"  Linha {i + 1} ({colunas} valores separados por espaço): ")
            valores = entrada.strip().split()
            if len(valores) == colunas:
                try:
                    dados.append([float(v) for v in valores])
                    break
                except ValueError:
                    print("  ⚠  Use apenas números.")
            else:
                print(f"  ⚠  Esperava {colunas} valores, recebeu {len(valores)}.")
    return np.array(dados)


def ler_vetor(nome: str, n: int) -> np.ndarray:
    """Lê um vetor coluna de tamanho n."""
    print(f"\nDigite o vetor {nome} ({n} valores separados por espaço):")
    while True:
        entrada = input("  > ").strip().split()
        if len(entrada) == n:
            try:
                return np.array([float(v) for v in entrada])
            except ValueError:
                print("  ⚠  Use apenas números.")
        else:
            print(f"  ⚠  Esperava {n} valores, recebeu {len(entrada)}.")


# ──────────────────────────────────────────────
#  Exibição
# ──────────────────────────────────────────────

def exibir_matriz(M: np.ndarray, titulo: str = ""):
    """Imprime uma matriz formatada."""
    if titulo:
        print(f"\n  {titulo}")
    for linha in M:
        print("  ", "  ".join(f"{v:10.4f}" for v in linha))


def exibir_vetor(v: np.ndarray, titulo: str = ""):
    """Imprime um vetor formatado."""
    if titulo:
        print(f"\n  {titulo}")
    for val in v:
        print(f"    {val:10.4f}")


# ──────────────────────────────────────────────
#  Operações
# ──────────────────────────────────────────────

def operacoes_basicas():
    print("\n=== OPERAÇÕES BÁSICAS ===")
    A = ler_matriz("A")
    B = ler_matriz("B")

    exibir_matriz(A, "Matriz A:")
    exibir_matriz(B, "Matriz B:")

    # Soma / subtração
    if A.shape == B.shape:
        exibir_matriz(A + B, "A + B:")
        exibir_matriz(A - B, "A - B:")
    else:
        print("\n  ⚠  Soma/subtração: dimensões incompatíveis (ignoradas).")

    # Multiplicação matricial
    if A.shape[1] == B.shape[0]:
        exibir_matriz(A @ B, "A × B:")
    else:
        print("\n  ⚠  Multiplicação A×B: colunas de A ≠ linhas de B (ignorada).")

    # Multiplicação por escalar
    escalar = float(input("\nMultiplicar A por escalar: "))
    exibir_matriz(escalar * A, f"{escalar} × A:")


def determinante_e_inversa():
    print("\n=== DETERMINANTE E INVERSA ===")
    A = ler_matriz("A (quadrada)")
    if A.shape[0] != A.shape[1]:
        print("  ⚠  A matriz precisa ser quadrada.")
        return

    exibir_matriz(A, "Matriz A:")

    det = np.linalg.det(A)
    print(f"\n  det(A) = {det:.6f}")

    if abs(det) < 1e-10:
        print("  ⚠  det ≈ 0 → matriz singular, inversa não existe.")
    else:
        exibir_matriz(np.linalg.inv(A), "A⁻¹ (inversa de A):")


def sistema_linear():
    print("\n=== SISTEMA LINEAR  Ax = b ===")
    A = ler_matriz("A (coeficientes)")
    if A.shape[0] != A.shape[1]:
        print("  ⚠  A precisa ser quadrada para este método.")
        return

    n = A.shape[0]
    b = ler_vetor("b (termos independentes)", n)

    exibir_matriz(A, "Matriz A:")
    exibir_vetor(b, "Vetor b:")

    det = np.linalg.det(A)
    print(f"\n  det(A) = {det:.6f}")

    if abs(det) < 1e-10:
        print("  ⚠  Sistema singular: pode não ter solução única.")
        # Tenta mínimos quadrados
        x, res, rank, sv = np.linalg.lstsq(A, b, rcond=None)
        exibir_vetor(x, "Solução por mínimos quadrados (x):")
    else:
        x = np.linalg.solve(A, b)
        exibir_vetor(x, "Solução exata (x):")

        # Verificação
        residuo = np.linalg.norm(A @ x - b)
        print(f"\n  Verificação  ‖Ax − b‖ = {residuo:.2e}")


# ──────────────────────────────────────────────
#  Menu principal
# ──────────────────────────────────────────────

MENU = """
╔══════════════════════════════════════╗
║      CALCULADORA DE MATRIZES         ║
╠══════════════════════════════════════╣
║  1 · Operações básicas               ║
║      (soma, subtração, multiplicação)║
║  2 · Determinante e inversa          ║
║  3 · Sistema linear  (Ax = b)        ║
║  0 · Sair                            ║
╚══════════════════════════════════════╝
"""

OPCOES = {
    "1": operacoes_basicas,
    "2": determinante_e_inversa,
    "3": sistema_linear,
}


def main():
    while True:
        print(MENU)
        escolha = input("Escolha uma opção: ").strip()
        if escolha == "0":
            print("\nAté logo! 👋\n")
            break
        elif escolha in OPCOES:
            try:
                OPCOES[escolha]()
            except Exception as e:
                print(f"\n  ❌ Erro inesperado: {e}")
        else:
            print("  ⚠  Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()