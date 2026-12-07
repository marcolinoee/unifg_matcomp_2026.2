# 04 — Arquitetura

O projeto segue a arquitetura em camadas comum da plataforma UrbanTech. Cada camada só depende das camadas abaixo dela.

```
┌───────────────────────────────────────┐
│ INTERFACE                             │  app.py (menu, --demo, --profiling)
│                                       │  src/utils/formatacao.py
├───────────────────────────────────────┤
│ CAMADA DE APLICAÇÃO                   │  src/services/servico_predicao.py
│ casos de uso / serviços / validações  │  src/services/profiling.py
│                                       │  src/utils/validacao.py
├───────────────────────────────────────┤
│ NÚCLEO MATEMÁTICO                     │  src/algorithms/frequencias.py
│ frequências / Bayes / métricas        │  src/algorithms/naive_bayes.py
│                                       │  src/algorithms/metricas.py
├───────────────────────────────────────┤
│ ESTRUTURAS DE DADOS                   │  src/models/ (registro, dataset,
│ dict / Counter / list / dataclass     │  distribuicao, resultado, esquema)
├───────────────────────────────────────┤
│ DADOS / I/O                           │  src/data/carregador.py (CSV)
│ dados sintéticos / arquivos / parser  │  src/data/gerador.py (sintéticos)
└───────────────────────────────────────┘
```

## Visualização opcional (site/)
O documento do projeto deixa interfaces web fora do escopo obrigatório, então o site é um **extra de visualização**, não um substituto do programa. Ele não treina nada: `src/services/exportar_modelo.py` grava as probabilidades aprendidas em `site/modelo.js`, e o `site/index.html` aplica a mesma fórmula de Bayes sobre um mapa 3D de Jaboatão dos Guararapes (MapLibre GL + OpenStreetMap).

## Estruturas de dados (seção A.6)

| Estrutura | Arquivo | Representação interna |
|---|---|---|
| `RegistroOcorrencia` | `src/models/registro.py` | dataclass imutável com `dict` de características + classe |
| `Dataset` | `src/models/dataset.py` | `list` de registros + lista de linhas descartadas |
| `DistribuicaoProbabilidade` | `src/models/distribuicao.py` | `dict` valor → probabilidade (soma 1, verificada por `assert`) |
| `ClassificadorBayesiano` | `src/algorithms/naive_bayes.py` | priors (1 distribuição) + condicionais (`dict[classe][atributo]` → distribuição) |
| `ResultadoClassificacao` | `src/models/resultado.py` | classe, probabilidade, posteriores e os números de cada etapa |

Escolhas:
- **`collections.Counter`** para frequências: incremento O(1) e leitura direta.
- **`dict` aninhado** para as condicionais: acesso O(1) a P(v | H).
- **Esquema centralizado** (`esquema.py`): atributos, valores e classes definidos num lugar só.

## Fluxo de dados

```
CSV ──carregar_csv──▶ Dataset ──dividir_treino_teste──▶ treino / teste
                       │ (validação + limpeza)
treino ──calcular_frequencias──▶ TabelaFrequencias
       ──calcular_probabilidades──▶ P(H)
       ──calcular_probabilidades_condicionais──▶ P(v | H)
evidência ──classificar──▶ ResultadoClassificacao ──formatar──▶ terminal
teste ──classificar_dataset──▶ previstos ──gerar_matriz_confusao──▶ métricas
```

## Tratamento de erros (Sprint 3)
Todas as exceções do domínio herdam de `BioPredictError` (`src/utils/excecoes.py`). A interface captura essa classe base e mostra a mensagem sem derrubar o programa. Invariantes matemáticas usam `assert` (por exemplo: uma distribuição precisa somar 1).

| Exceção | Quando |
|---|---|
| `DadosInvalidosError` | arquivo inexistente, ilegível ou sem colunas obrigatórias |
| `DatasetVazioError` | nenhum registro válido |
| `RegistroIncompletoError` | atributo ou classe ausente/vazio |
| `CategoriaInexistenteError` | valor fora do esquema (ex.: `chuva = extrema`) |
| `ClasseDesconhecidaError` | classe fora de BAIXO/ALTO |
| `ModeloNaoTreinadoError` | classificar ou avaliar antes de treinar |
