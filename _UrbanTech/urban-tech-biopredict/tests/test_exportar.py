"""Testes do exportador do modelo para o site."""

import json

import pytest

from src.services.exportar_modelo import exportar_modelo, montar_modelo
from src.services.servico_predicao import ServicoPredicao


@pytest.fixture
def csv_sintetico(tmp_path):
    caminho = tmp_path / "ocorrencias.csv"
    ServicoPredicao().gerar_dataset_sintetico(caminho, n=500)
    return caminho


def test_modelo_exportado_reproduz_o_python(csv_sintetico, evidencia_risco):
    dados = montar_modelo(csv_sintetico)
    # Refaz a conta de Bayes só com o que foi exportado
    numeradores = {}
    for classe in dados["classes"]:
        p = dados["priors"][classe]
        for atributo in dados["atributos"]:
            p *= dados["condicionais"][classe][atributo][evidencia_risco[atributo]]
        numeradores[classe] = p
    p_alto = numeradores["ALTO"] / sum(numeradores.values())

    servico = ServicoPredicao()
    servico.carregar(csv_sintetico)
    servico.treinar()
    assert servico.classificar(evidencia_risco).probabilidades["ALTO"] == pytest.approx(p_alto)


def test_arquivo_js_valido(csv_sintetico, tmp_path):
    destino = exportar_modelo(csv_sintetico, tmp_path / "site" / "modelo.js")
    texto = destino.read_text(encoding="utf-8")
    assert texto.startswith("// Gerado por")
    corpo = texto.split("window.BIOPREDICT_MODELO = ", 1)[1].rstrip().rstrip(";")
    dados = json.loads(corpo)
    assert set(dados["priors"]) == {"BAIXO", "ALTO"}
    assert dados["n_treino"] + dados["n_teste"] > 0
    assert sum(dados["priors"].values()) == pytest.approx(1.0)
