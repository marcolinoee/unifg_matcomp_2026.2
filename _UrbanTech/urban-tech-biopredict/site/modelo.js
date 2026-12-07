// Gerado por: python -m src.services.exportar_modelo — não edite à mão.
window.BIOPREDICT_MODELO = {
 "versao": "1.0.0",
 "algoritmo": "Naive Bayes categórico com suavização de Laplace",
 "alpha": 1.0,
 "n_treino": 1389,
 "n_teste": 596,
 "classes": [
  "BAIXO",
  "ALTO"
 ],
 "atributos": [
  "chuva",
  "temperatura",
  "regiao",
  "historico"
 ],
 "valores": {
  "chuva": [
   "baixa",
   "media",
   "alta"
  ],
  "temperatura": [
   "baixa",
   "media",
   "alta"
  ],
  "regiao": [
   "alta",
   "media",
   "baixa"
  ],
  "historico": [
   "baixo",
   "medio",
   "alto"
  ]
 },
 "priors": {
  "BAIXO": 0.550755939524838,
  "ALTO": 0.44924406047516197
 },
 "condicionais": {
  "BAIXO": {
   "chuva": {
    "baixa": 0.5885416666666666,
    "media": 0.3059895833333333,
    "alta": 0.10546875
   },
   "temperatura": {
    "baixa": 0.2526041666666667,
    "media": 0.46484375,
    "alta": 0.2825520833333333
   },
   "regiao": {
    "alta": 0.3958333333333333,
    "media": 0.421875,
    "baixa": 0.18229166666666666
   },
   "historico": {
    "baixo": 0.515625,
    "medio": 0.3346354166666667,
    "alto": 0.14973958333333334
   }
  },
  "ALTO": {
   "chuva": {
    "baixa": 0.2759170653907496,
    "media": 0.3875598086124402,
    "alta": 0.3365231259968102
   },
   "temperatura": {
    "baixa": 0.2631578947368421,
    "media": 0.4513556618819777,
    "alta": 0.28548644338118023
   },
   "regiao": {
    "alta": 0.189792663476874,
    "media": 0.3620414673046252,
    "baixa": 0.4481658692185008
   },
   "historico": {
    "baixo": 0.34290271132376393,
    "medio": 0.3748006379585327,
    "alto": 0.2822966507177033
   }
  }
 },
 "matriz": {
  "BAIXO": {
   "BAIXO": 270,
   "ALTO": 60
  },
  "ALTO": {
   "BAIXO": 89,
   "ALTO": 177
  }
 },
 "metricas": {
  "total": 596,
  "acertos": 447,
  "vp": 177,
  "fp": 60,
  "fn": 89,
  "vn": 270,
  "acuracia": 0.75,
  "precisao": 0.7468354430379747,
  "recall": 0.6654135338345865,
  "especificidade": 0.8181818181818182,
  "f1": 0.7037773359840954
 }
};
