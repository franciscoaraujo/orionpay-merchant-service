"""Leva o bloco "Regras compartilhadas" (docs/agents/regras-compartilhadas.md) ao AGENTS.md dos outros serviços.

As regras transversais (skills, ADRs, schema) vivem só neste repositório. Os outros serviços não copiam o texto:
o AGENTS.md deles tem este bloco, só com links para cá, entre os marcadores abaixo. Mudou o bloco ou criou um ADR?
Rode este script e mande o PR de cada repositório junto.

Uso (repositórios irmãos na mesma pasta, como em oriopay-projects/backend):
    python -I tools/agents/sync_regras_compartilhadas.py            # atualiza o bloco em cada AGENTS.md
    python -I tools/agents/sync_regras_compartilhadas.py --check    # só confere; sai com 1 se algum está desatualizado
    python -I tools/agents/sync_regras_compartilhadas.py --repos-dir <pasta com os repositórios>
"""
import argparse
import pathlib
import sys

SATELITES = [
    "orionpay.merchant.settlement",
    "orionpay-merchant-payout",
    "orionpay-merchant-reconciliation",
    "orionpay-interchange-visa",
]
INICIO = ("<!-- regras-compartilhadas:inicio. Gerado a partir de orionpay-merchant-service/docs/agents/"
          "regras-compartilhadas.md por tools/agents/sync_regras_compartilhadas.py; não edite aqui. -->")
FIM = "<!-- regras-compartilhadas:fim -->"

AQUI = pathlib.Path(__file__).resolve().parents[2]


def bloco() -> str:
    texto = (AQUI / "docs" / "agents" / "regras-compartilhadas.md").read_text(encoding="utf-8").strip()
    return f"{INICIO}\n{texto}\n{FIM}"


def com_bloco(atual: str, novo: str) -> str:
    """AGENTS.md com o bloco novo: troca o que está entre os marcadores ou, sem eles, acrescenta no fim."""
    i, f = atual.find(INICIO[:40]), atual.find(FIM)
    if i >= 0 and f > i:
        inicio_linha = atual.rfind("\n", 0, i) + 1
        return atual[:inicio_linha] + novo + atual[f + len(FIM):]
    return atual.rstrip("\n") + "\n\n" + novo + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="só confere, não grava")
    ap.add_argument("--repos-dir", type=pathlib.Path, default=AQUI.parent,
                    help="pasta com os repositórios irmãos (padrão: a pasta deste repositório)")
    args = ap.parse_args()

    novo = bloco()
    problemas = 0
    for nome in SATELITES:
        agents = args.repos_dir / nome / "AGENTS.md"
        if not agents.exists():
            print(f"FALTA   {nome}: sem AGENTS.md (crie um com o CLAUDE.md apontando para ele)")
            problemas += 1
            continue
        atual = agents.read_text(encoding="utf-8")
        desejado = com_bloco(atual, novo)
        if desejado == atual:
            print(f"ok      {nome}")
        elif args.check:
            print(f"VELHO   {nome}: bloco de regras compartilhadas desatualizado ou ausente")
            problemas += 1
        else:
            agents.write_text(desejado, encoding="utf-8", newline="\n")
            print(f"gravado {nome}")
    return 1 if problemas else 0


if __name__ == "__main__":
    sys.exit(main())
