# 07 — Testes

> Sprint 5 — Qualidade

## Como rodar
```bash
pip install -r requirements.txt
pytest                                   # todos os testes
pytest --cov=src --cov=app --cov-report=term-missing   # com cobertura
```

Situação na release v1.0.0: **76 testes passando, cobertura de 96%**.

## Organização

| Arquivo | O que testa |
|---|---|
| `tests/test_models.py` | entidades: normalização do registro, divisão treino/teste reproduzível, distribuições e suavização de Laplace |
| `tests/test_algorithms.py` | frequências, priors e condicionais **conferidos com contas feitas à mão**; Naive Bayes; matriz e métricas com o exemplo da seção A.8 do documento |
| `tests/test_services.py` | pipeline completo, ordem dos passos, ida e volta do CSV, profiling, formatação e a interface (`--demo` e menu) |
| `tests/test_edge_cases.py` | os 7 casos obrigatórios da seção A.9 |
| `tests/test_exportar.py` | o modelo exportado para o site reproduz exatamente a probabilidade calculada pelo Python |

## Casos de borda obrigatórios (seção A.9)

| Caso | Classe de teste | Comportamento esperado |
|---|---|---|
| Dataset vazio | `TestDatasetVazio` | `DatasetVazioError` (arquivo vazio, só cabeçalho, treino sem registros, todas as linhas inválidas) |
| Registro incompleto | `TestRegistroIncompleto` | linha descartada com número e motivo; `RegistroIncompletoError` no modo estrito |
| Classe desconhecida | `TestClasseDesconhecida` | `ClasseDesconhecidaError`; no CSV a linha é descartada |
| Probabilidade zero | `TestProbabilidadeZero` | com α = 1 nada zera; com α = 0 um único zero anula a classe; P(E) = 0 tratado sem divisão por zero |
| Categoria inexistente | `TestCategoriaInexistente` | `CategoriaInexistenteError` listando os valores válidos |
| Entrada válida | `TestEntradaValida` | maiúsculas, acentos e espaços são normalizados e aceitos |
| Entrada inválida | `TestEntradaInvalida` | arquivo inexistente, colunas faltando, arquivo não UTF-8, parâmetros inválidos |

## Testes que conferem a matemática
`TestNaiveBayes.test_conta_feita_a_mao` usa um dataset de 4 registros e compara o resultado do código com a conta feita no papel:

- Numerador ALTO = 3/4 · (3/6)⁴
- Numerador BAIXO = 1/4 · (1/4)⁴
- P(ALTO | E) = ALTO / (ALTO + BAIXO)

`TestMetricas.test_exemplo_do_documento` usa a matriz da seção A.8 (80, 10, 8, 52) e confere VP = 52, FP = 10, FN = 8, VN = 80, acurácia = 132/150.

## Integração contínua
`.github/workflows/testes.yml` roda o pytest com cobertura a cada push e pull request.
