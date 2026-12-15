# TODO, Dengue Forecast Prediction (DFP)

Artigo que compara o TimesFM 2.5 zero-shot com modelos treinados por cidade na previsão mensal de dengue em 8 capitais. Objetivo atual: submeter o manuscrito ao PLOS ONE até 30/12/2026 (prorrogação confirmada pela revista em 12/12).

---

## STATUS ATUAL DO ROADMAP

### Concluido e deployado
- [x] **Critério de decisão fixado antes da primeira rodada** (commit `0f7fdd6`, 2026-09-23)
- [x] **Revisão de linguagem científica mergeada na main** (commit `c88e04e`, 2026-11-13)
- [x] **Cover letter do PLOS ONE revista** (commit `89ecc09`, 2026-11-29)
- [x] **"pre-registered" trocado por "pre-specified" no manuscrito, nas tabelas e na Fig 10** (commit `0ca4be1`, 2026-11-29)
- [x] **Submissão ao PLOS NTD (24/10), rejeição (05/11) e transferência ao PLOS ONE (08/11)**: detalhe em PROGRESS.md

### EM PROGRESSO (parado aqui, para retomar)
- [ ] **Submissão ao PLOS ONE** (prazo 30/12/2026): manuscrito transferido, rascunho em "Incomplete Submissions" no sistema da revista. Falta o ok do Alexandre à versão de 29/11 e à ordem de autoria (e-mail de 29/11 sem resposta; cobrança em rascunho desde 11/12).
  - **Como retomar:** `cd ~/Projetos/dengue-time-series && git fetch && tail -20 PROGRESS.md` (seção "Estado de 2026-12-12"), depois conferir a caixa de e-mail do PLOS ONE e do Alexandre.

### PROXIMOS PASSOS NA ORDEM
- [ ] **Ok do Alexandre** à versão de 29/11 e à ordem de autoria: sem ele a carta não pode afirmar que todos os autores aprovaram. Fonte: PROGRESS.md, "Estado de 2026-12-12", passo 1.
- [ ] **Frase sobre as 8 capitais no Methods**: o repositório não registra o critério da escolha (lista igual desde 7ceed7f); o Fabiano precisa dizer o motivo real, senão o texto só descreve o conjunto. Fonte: PROGRESS.md, passo 2.
- [ ] **Abstract estruturado ou parágrafo único**: conferir a regra do PLOS ONE. Fonte: PROGRESS.md, passo 3.
- Os outros 3 passos da lista de 12/12 (subir o PDF de 29/11, a Fig 10 e a cover letter; marcar as declarações; Zenodo e DOI) estão em PROGRESS.md, passos 4 a 6.

Detalhe e histórico em PROGRESS.md.

---

## INFRA
- Ambiente: `.venv` com Python 3.12 e os pins de `requirements.txt`; TimesFM e Prophet em `requirements-optional.txt`.
- Teste: `PYTHONPATH=src python -m pytest tests/ -q`. Manuscrito: `make paper PYTHON=.venv/bin/python`.
- Push na main só com ok explícito do Fabiano.

## HISTORICO
- Estado vivo e decisões até 12/12/2026 estão em PROGRESS.md (registro histórico). Este TODO é fino: a migração completa fica para a próxima /stop.
- Descartado (de PROGRESS.md, seção Descartado): afirmar superioridade do TimesFM ("7 de 8"); submeter o manuscrito do repositório dengue-timeseries-skforecast (arquivado); RSBMT como revista-alvo.
