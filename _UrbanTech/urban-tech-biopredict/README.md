# BioPredict — Sistema Probabilístico de Predição de Ocorrências Urbanas

**Plataforma UrbanTech · Squad 4 · Matemática Discreta e Algoritmos**

O BioPredict estima a **classe de risco** (BAIXO ou ALTO) e a **probabilidade** de uma ocorrência urbana, como um alagamento, a partir de características observadas. O núcleo matemático é o **Teorema de Bayes** no formato **Naive Bayes**, implementado do zero em Python com contagens, probabilidades condicionais e suavização de Laplace.

```
Entrada:  chuva = alta | temperatura = media | regiao = baixa | historico = alto

Risco de ocorrência: ALTO
Probabilidade: 92%
```

> ⚠️ Os dados desta versão são **sintéticos** (gerados por `src/data/gerador.py`). O sistema está pronto para receber dados reais no mesmo formato CSV.

## Como rodar

Requisitos: Python 3.10 ou superior.

```bash
git clone https://github.com/MikaelAntonio1/biopredict.git
cd biopredict
python -m venv .venv
# Windows: .venv\Scripts\activate   |   Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
```

| Comando | O que faz |
|---|---|
| `python app.py --demo` | demonstração completa: carrega, treina, classifica, explica o cálculo e avalia |
| `python app.py` | menu interativo |
| `python app.py --profiling` | mede tempo e memória de 100 a 100.000 registros e gera os gráficos |
| `python -m src.services.exportar_modelo` | exporta o modelo treinado para o site (`site/modelo.js`) |
| `pytest` | roda os 76 testes |
| `pytest --cov=src --cov=app` | testes com cobertura (96%) |

## Demonstração visual (site)

Mapa 3D de Jaboatão dos Guararapes com as áreas de risco: **https://mikaelantonio1.github.io/biopredict/site/**

O site não tem um modelo próprio: ele lê `site/modelo.js`, gerado pelo comando `python -m src.services.exportar_modelo`, e aplica a mesma fórmula de Bayes do Python. Para a mesma entrada, site e programa dão exatamente o mesmo resultado (conferido nas 81 combinações possíveis de atributos). No site, a chuva e a temperatura formam o cenário escolhido pelo usuário, e cada área tem seu relevo e histórico.

## Como funciona

$$P(H \mid E) = \frac{P(E \mid H) \cdot P(H)}{P(E)} \qquad P(E \mid H) = \prod_i P(e_i \mid H)$$

1. **Dados** → lê o CSV e descarta linhas inválidas, informando o motivo de cada descarte.
2. **Frequências** → conta quantas vezes cada classe e cada (classe, atributo, valor) aparecem.
3. **Probabilidades** → P(H) = n_H / n e P(v | H) com suavização de Laplace (α = 1).
4. **Naive Bayes** → multiplica a priori pelas verossimilhanças e normaliza por P(E).
5. **Classificação** → escolhe a classe de maior probabilidade.
6. **Avaliação** → matriz de confusão e métricas no conjunto de teste (30%).

Exemplo com todas as contas em [`docs/03_modelagem_matematica.md`](docs/03_modelagem_matematica.md).

## Resultados (v1.0.0)

| Acurácia | Precisão | Recall | Especificidade | Referência (chute da classe mais comum) |
|---:|---:|---:|---:|---:|
| 75,0% | 74,7% | 66,5% | 81,8% | 55,4% |

| Desempenho | Medição |
|---|---|
| Treino de 100.000 registros | ~0,09 s (O(n)) |
| Classificação | ~5 µs por ocorrência (O(1) em n) |
| Memória do modelo | ~7 KB, constante |
| Otimização guiada pelo cProfile | classificação ~2,9× mais rápida |

![Tempo × n](reports/figures/tempo_vs_n.png)

Detalhes em [`docs/06_complexidade.md`](docs/06_complexidade.md) e [`docs/08_resultados.md`](docs/08_resultados.md).

## Estrutura

```
urban-tech-biopredict/
├── app.py                  # interface: menu, --demo e --profiling
├── docs/                   # documentação (visão, requisitos, matemática, arquitetura...)
├── src/
│   ├── models/             # entidades: RegistroOcorrencia, Dataset, DistribuicaoProbabilidade...
│   ├── algorithms/         # núcleo matemático: frequências, Naive Bayes, métricas
│   ├── data/               # leitura/limpeza de CSV e gerador de dados sintéticos
│   ├── services/           # casos de uso e profiling
│   └── utils/              # exceções, validação e formatação
├── tests/                  # pytest (inclui os casos de borda da seção A.9)
├── data/raw/               # dataset sintético
├── notebooks/              # exploração dos dados
├── reports/                # complexidade, profiling e gráficos
└── site/                   # mapa 3D (HTML) que usa o modelo exportado
```

## Requisitos funcionais → código

| RF | Descrição | Função |
|---|---|---|
| RF01 | Carregar dataset | `src/data/carregador.py::carregar_csv` |
| RF02 | Validar dados | `src/utils/validacao.py::validar_caracteristicas` |
| RF03 | Calcular frequências | `src/algorithms/frequencias.py::calcular_frequencias` |
| RF04 | Calcular probabilidades | `src/algorithms/frequencias.py::calcular_probabilidades` |
| RF05 | Probabilidades condicionais | `src/algorithms/frequencias.py::calcular_probabilidades_condicionais` |
| RF06 | Aplicar Bayes | `src/algorithms/naive_bayes.py::ClassificadorBayesiano.aplicar_bayes` |
| RF07 | Classificar ocorrência | `src/algorithms/naive_bayes.py::ClassificadorBayesiano.classificar` |
| RF08 | Matriz de confusão | `src/algorithms/metricas.py::gerar_matriz_confusao` |
| RF09 | Métricas básicas | `src/algorithms/metricas.py::calcular_metricas` |
| RF10 | Apresentar resultado | `src/utils/formatacao.py` e `app.py` |

## Documentação

1. [Visão do produto](docs/01_visao_produto.md)
2. [Requisitos](docs/02_requisitos.md)
3. [Modelagem matemática](docs/03_modelagem_matematica.md)
4. [Arquitetura](docs/04_arquitetura.md)
5. [Algoritmos](docs/05_algoritmos.md)
6. [Complexidade](docs/06_complexidade.md)
7. [Testes](docs/07_testes.md)
8. [Resultados](docs/08_resultados.md)

## Fluxo de trabalho no Git

```
main
 ├── feature/modelagem
 ├── feature/algoritmo
 ├── feature/testes
 └── feature/interface
```
Criar branch → desenvolver → testar → commit → pull request → review de outro membro → merge.

**Definition of Done**: código implementado e executando, docstring, teste criado e executado, caso de borda considerado, commit feito e revisado por outro integrante.

## Equipe — Squad 4

Matteus Otto · Ítalo Diego · Mikael Antônio · Lara Dantas · Vitória Beatriz · Djalma Luiz · Miguel Luiz · Anthony Vasconcelos

## Licença

[MIT](LICENSE)
