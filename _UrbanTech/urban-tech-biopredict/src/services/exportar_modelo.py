"""Exporta o modelo Naive Bayes treinado para o site (site/modelo.js).

O site com o mapa 3D não treina nada: ele só lê as probabilidades que o
Python calculou e aplica a mesma fórmula de Bayes. Assim, para a mesma
entrada, site e programa dão exatamente o mesmo resultado.

Uso:  python -m src.services.exportar_modelo
"""

import json
from pathlib import Path

from src import __version__
from src.models.esquema import ATRIBUTOS, CLASSES, VALORES_VALIDOS
from src.services.servico_predicao import ServicoPredicao

RAIZ = Path(__file__).resolve().parents[2]
CSV_PADRAO = RAIZ / "data" / "raw" / "ocorrencias.csv"
DESTINO_PADRAO = RAIZ / "site" / "modelo.js"


def montar_modelo(caminho_csv: str | Path = CSV_PADRAO, semente: int = 42,
                  proporcao_teste: float = 0.3) -> dict:
    """Treina como no ``app.py --demo`` e devolve o modelo como dicionário."""
    servico = ServicoPredicao(semente=semente, proporcao_teste=proporcao_teste)
    resumo = servico.executar_pipeline(caminho_csv)
    modelo = servico.modelo
    return {
        "versao": __version__,
        "algoritmo": "Naive Bayes categórico com suavização de Laplace",
        "alpha": modelo.alpha,
        "n_treino": resumo["treino"],
        "n_teste": resumo["teste"],
        "classes": list(CLASSES),
        "atributos": list(ATRIBUTOS),
        "valores": {a: list(v) for a, v in VALORES_VALIDOS.items()},
        "priors": modelo.priors.como_dict(),
        "condicionais": {c: {a: modelo.condicionais[c][a].como_dict() for a in ATRIBUTOS} for c in CLASSES},
        "matriz": resumo["matriz"],
        "metricas": resumo["metricas"],
    }


def exportar_modelo(caminho_csv: str | Path = CSV_PADRAO, destino: str | Path = DESTINO_PADRAO) -> Path:
    """Grava ``window.BIOPREDICT_MODELO = {...};`` para o site carregar com <script>.

    Usamos um arquivo .js (e não .json) para o site funcionar também quando
    aberto direto do computador, sem servidor.
    """
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    dados = json.dumps(montar_modelo(caminho_csv), ensure_ascii=False, indent=1)
    destino.write_text(
        "// Gerado por: python -m src.services.exportar_modelo — não edite à mão.\n"
        f"window.BIOPREDICT_MODELO = {dados};\n",
        encoding="utf-8",
    )
    return destino


if __name__ == "__main__":
    print(f"Modelo exportado para {exportar_modelo()}")
