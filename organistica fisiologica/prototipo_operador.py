"""Protótipo mínimo e didático para testar lumpability forte.

Uso: python prototipo_operador.py
Não depende de bibliotecas externas. Matriz geradora com convenção:
L[x][z] é a taxa de x -> z; linhas somam zero.
"""
from collections import defaultdict

def validate_generator(L, tol=1e-12):
    n = len(L)
    assert all(len(row) == n for row in L), "L deve ser quadrada"
    for i, row in enumerate(L):
        assert abs(sum(row)) < tol, f"Linha {i} não soma zero"
        for j, v in enumerate(row):
            if i != j:
                assert v >= -tol, "Taxa fora da diagonal deve ser não negativa"

def lumpability_report(L, blocks, tol=1e-12):
    """blocks: dict macro_label -> list of micro indices."""
    validate_generator(L)
    labels = {}
    for macro, members in blocks.items():
        for x in members:
            if x in labels:
                raise ValueError("Microestado aparece em mais de um bloco")
            labels[x] = macro
    if len(labels) != len(L):
        raise ValueError("Os blocos devem cobrir todos os microestados")

    report = []
    for A, members in blocks.items():
        for B, targets in blocks.items():
            rates = []
            for x in members:
                rates.append(sum(L[x][z] for z in targets))
            exact = max(rates) - min(rates) <= tol
            report.append({
                "from": A, "to": B, "rates_by_microstate": rates,
                "strong_lumpability_condition": exact
            })
    return report

def main():
    # x0,x1 -> A; x2,x3 -> B.
    # x0 sai de A para B à taxa 1; x1 sai à taxa 4: falha de lumpability.
    L = [
        [-1.0, 0.0, 1.0, 0.0],
        [0.0, -4.0, 0.0, 4.0],
        [1.0, 0.0, -1.0, 0.0],
        [0.0, 1.0, 0.0, -1.0],
    ]
    blocks = {"A": [0, 1], "B": [2, 3]}
    report = lumpability_report(L, blocks)
    print("Relatório de lumpability forte")
    for row in report:
        print(row)
    print("\nInterpretação: basta uma condição falhar para que a agregação")
    print("não seja uma cadeia de Markov exata para toda distribuição inicial.")

if __name__ == "__main__":
    main()
