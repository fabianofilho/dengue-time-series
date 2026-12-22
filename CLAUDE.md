## Estado e turno da noite
- Estado: ler TODO.md (EM PROGRESSO, depois PROXIMOS PASSOS NA ORDEM) e BACKLOG.md na raiz antes de agir. A /stop atualiza o TODO.md.
- Turno da noite (/night-review): branch noite/AAAA-MM-DD, relatório NOITE-AAAA-MM-DD.md na raiz, só commit local.
- Push de branch própria e PR em rascunho, quando o Fabiano pediu o trabalho: ok. Push na main, merge, deploy, publicação e envio externo: só com ok explícito dele (no turno da noite, nada disso).
- Segredo, .env e dado de paciente nunca entram em TODO, BACKLOG, CLAUDE.md ou relatório.
- PROGRESS.md: histórico, decisões e aprendizados até a migração completa pela /stop.

## Sobre este projeto

Benchmark comparativo de modelos de forecasting de dengue em 8 capitais brasileiras
(2010 a 2024), com dados mensais do InfoDengue (Fiocruz/FGV).

Escopo: SaTScan foi descartado do artigo por decisao do Fabiano. Nao reintroduzir
analise de cluster sem pedido explicito.

Consolida o trabalho do repo fabianofilho/dengue-timeseries-skforecast com o
benchmark de 8 cidades e agregacao por regiao do fork de falco-md (Wilson Falco).

Cidades: Sao Paulo, Rio de Janeiro, Belo Horizonte, Brasilia, Fortaleza, Recife,
Manaus e Salvador.

## Stack
- Python 3.12
- skforecast (ForecasterRecursive), scikit-learn
- LightGBM, XGBoost, CatBoost, RandomForest, Ridge
- statsmodels (SARIMAX), prophet
- TimesFM 2.5 opcional, importado antes de catboost/lightgbm/xgboost para
  evitar segfault de biblioteca nativa no macOS ARM

## Validacao
Rolling origin com janela expansiva: horizonte 12 meses, treino minimo 48 meses,
passo 1 mes. 119 folds por cidade, 1.428 previsoes por modelo por cidade,
79.968 no total (7 modelos x 8 cidades). Metricas: MAE, RMSE e sMAPE.

Serie de 178 meses, fevereiro/2010 a novembro/2024. Nao e 180 meses nem
2010-01 a 2024-12: a agregacao por semana epidemiologica descarta os meses
cobertos so em parte nas duas pontas. Os numeros 180, 121, 1.452 e 81.312
circularam neste repo e estao errados; se aparecerem em algum lugar, e texto
que nao acompanhou a correcao da agregacao.

Todo numero citado sai de paper/verified_numbers.json, gerado por
scripts/build_paper_assets.py, e os blocos numericos do README saem de
scripts/build_readme.py. Nenhum dos dois aceita valor digitado a mao;
`python scripts/build_readme.py --check` falha se o README divergir.

## Armadilha conhecida: scaling no Ridge
O Ridge e o unico modelo do benchmark que nao e invariante a escala. Sem
StandardScaler nos lags, a penalidade L2 e desprezivel diante de contagens na
casa dos milhares e os folds iniciais ficam quase singulares; a previsao
recursiva de 12 passos entao explode (em Salvador, um unico fold chegou a
8.7e14 casos e contaminou o MAE da cidade inteira). O `ridge_forecaster` ja
passa `transformer_y=StandardScaler()`. As arvores passam None de proposito,
para nao alterar os resultados ja publicados delas.

O sMAPE nao denuncia isso: e limitado, entao absorve divergencia de qualquer
magnitude. Ao adicionar modelo novo, sempre conferir MAE e RMSE tambem.

## O piso da comparacao
O benchmark tem um oitavo modelo, o `seasonal_naive`, que repete o mesmo mes do
ano anterior. Ele nao e competidor, e o piso: um modelo que nao bate isso nao
aprendeu nada que a sazonalidade sozinha ja nao diga.

O criterio de decisao esta em results/criterion.json, fixado e commitado antes
da primeira execucao do teste. scripts/run_uncertainty.py le aquele arquivo e
nao aceita criterio por linha de comando, de proposito.

Veredito atual: nenhum dos 12 modelos bate o piso, em 0 de 8 cidades. O ponto
estimado favorece o melhor modelo em todas elas (RelMAE de 0,665 a 0,966),
mas o
Diebold-Mariano por horizonte nao acompanha. Ao ler qualquer afirmacao de
vitoria neste repo, checar se ela e entre os 7 modelos ou contra o piso: sao
coisas diferentes e so a primeira se sustenta.

## Modelos globais multi-serie
Cinco modelos `global_*` treinam nas 8 cidades ao mesmo tempo
(ForecasterRecursiveMultiSeries), e existem para testar a premissa de que nao
ha nada a aprender de uma cidade que sirva para outra.

Duas decisoes de especificacao que mudam o resultado, em
src/dengue_forecast/global_models.py: padronizacao POR SERIE e identidade da
cidade como indicadora (`encoding="onehot"`). Sem a padronizacao o treino
conjunto e dominado por Sao Paulo, que tem media mensal 15x a de Salvador, e o
modelo "global" vira um modelo de Sao Paulo aplicado as outras sete. Isso nao e
o mesmo assunto da armadilha do Ridge acima: la o problema e condicionamento
numerico dentro de uma serie, aqui e o peso relativo entre series, e por isso
vale tambem para as arvores. O default do skforecast para encoding e "ordinal",
que numera as cidades e impoe uma ordem inexistente que as arvores usam para
partir.

Comparar global com local so faz sentido com o MESMO estimador: global_lgbm
contra lgbm. Comparar global_lgbm com catboost mistura o efeito de agrupar com
o de trocar de estimador. O mapa esta em LOCAL_COUNTERPART, e ha teste que
exige que todo global tenha par declarado.

Resultado: agrupar ajuda de forma confirmada em 6 de 40 pares cidade-estimador
e atrapalha em 1. Nenhum modelo global bate o naive sazonal, e no Rio os
globais ficam entre 1,79 e 2,93 de RelMAE, ou seja, erram bem mais que repetir
o ano anterior.

## Armadilha conhecida: "TimesFM vence em 7 de 8" depende de quem esta no pool
Entre os 7 modelos publicados, o TimesFM lidera por sMAPE em 7 das 8 cidades.
Com os 5 globais no pool, lidera em 5: perde Belo Horizonte e Manaus para o
global_randomforest e Brasilia para o global_catboost.

Nenhuma dessas tres inversoes e confirmada pelo criterio (DM 0/12, 0/12 e
1/12), entao nao se pode dizer que o global bate o TimesFM. O que se pode dizer
e que a contagem 7/8 nao sobrevive a entrada de um baseline que o artigo nao
tem, e que a diferenca entre os dois nao e distinguivel de ruido. Ao citar
qualquer contagem de vitorias, dizer contra quem.

## Armadilha conhecida: toda contagem "por cidade" depende de quem esta no CSV
Os CSVs de results/ tem 13 modelos: os 7 do artigo, o piso sazonal e 5 globais.
Toda contagem de vitorias nas tabelas e figuras e feita sobre os modelos
presentes no arquivo, entao acrescentar modelo muda numero publicado sem
levantar excecao nenhuma. Ja aconteceu em tres lugares:

- linha "TimesFM ranked first" da Tabela 7: iria de 5/8, 6/8 e 5/8 para 3/8,
  3/8 e 1/8 nos horizontes longos
- coluna de vitorias da Tabela 5
- painel de cobertura ao longo do tempo da Figura 6

Todas as tres estao contidas: `MODELS` e a lista publicada, horizon_metrics
filtra por ela, e os loaders de intervalo passam por `_so_publicados`, que
tambem levanta erro se faltar modelo do artigo. tests/test_paper_guards.py
existe para que a proxima pessoa que acrescentar modelo veja falha em vez de
numero diferente. Ao acrescentar consumidor novo de results/, checar se ele
conta por cidade.

## Armadilha conhecida: intervalo e por modelo, ensemble nao e
A calibracao conformal de um modelo usa apenas os residuos passados dele
proprio, entao run_intervals pode rodar todos os 13 modelos do CSV sem mexer no
intervalo dos outros. Medido: divergencia maxima 3,6e-12 nas 11 colunas
numericas dos 7 publicados ao incluir os globais.

O ensemble nao tem essa propriedade. O conjunto de membros muda o resultado de
TODA abordagem, inclusive das que nao estimam nada: a mediana de 7 previsoes
nao e a mediana de 12. Por isso run_ensembles recebe `--members` e `--out-suffix`
e cada variante escreve no proprio arquivo, e table6 tem guarda que recusa o
arquivo errado em vez de gerar uma Tabela 6 diferente em silencio. O piso
sazonal fica de fora dos dois conjuntos: ele e a regua contra a qual o ensemble
e julgado.

Resultado: com os globais no conjunto, o ensemble bate o melhor membro em 3 de
8 cidades, contra 1 de 8 com os 7 do artigo. A mediana melhora de 78,98 para
76,93 de sMAPE medio e ainda assim fica atras do TimesFM sozinho (74,94).

## Comandos uteis
- `python -m venv .venv && .venv/bin/python -m pip install -r requirements.txt` - setup
- `make benchmark-all` - benchmark das 8 cidades. Termina com exit code diferente
  de zero se algum modelo perder alguma janela, dizendo qual perdeu quais.
- `PYTHONPATH=src python scripts/run_global_benchmark.py` - modelos multi-serie
- `PYTHONPATH=src python scripts/run_uncertainty.py` - bootstrap, DM e veredito
- `PYTHONPATH=src python scripts/run_intervals.py` - intervalos conformais
- `PYTHONPATH=src python scripts/run_ensembles.py` - combinacoes, 7 membros
- `PYTHONPATH=src python scripts/run_ensembles.py --members publicados,globais --out-suffix _with_global`
- `PYTHONPATH=src python scripts/build_paper_assets.py && python scripts/build_readme.py`
- `make paper PYTHON=.venv/bin/python` - manuscrito PLOS NTD: gera de paper/plos/manuscript_src.tex
  o PDF de submissao, os TIFF e o .docx de revisao em build/plos/, e roda check_numbers,
  check_credit e check_artifacts. O texto do artigo mora SO em manuscript_src.tex; numero
  entra por \V{expr} contra verified_numbers.json, nunca digitado
- `PYTHONPATH=src python -m pytest tests/ -q` - 90 testes
- `make` - ver alvos disponiveis

Prophet e TimesFM estao em requirements-optional.txt. O Prophet saiu do default
de --models porque falhou em 7 das 8 cidades e nao entra em nenhum numero
publicado; a classe continua existindo.

## Armadilha conhecida: populacao do IBGE
Nao usar a tabela de estimativas (SIDRA 6579) direto como denominador. Ela
mistura dois regimes: ate 2021 e a projecao anterior ao Censo 2022, que o censo
revisou para baixo entre -7,6% (Sao Paulo) e -16,6% (Salvador). Concatenar gera
degrau em 2022 em todas as cidades, e qualquer analise de taxa le isso como
sinal epidemiologico.

scripts/fetch_ibge.py ancora nos Censos 2010 e 2022 e interpola
geometricamente. Variacao anual maxima resultante: 1,14% (Manaus).
