# PROGRESS: Dengue Forecast Prediction (DFP)

Estado vivo e próximos passos migraram para TODO.md; este arquivo é o registro histórico.

Atualizado em 2026-11-09: **PLOS NTD rejeitou em 05/11 (PNTD-D-26-02067, sem comentários de revisores no e-mail) e ofereceu transferência ao PLOS ONE (oferta vale até 04/01/2027). Transferido em 08/11; em 09/11 o PLOS ONE devolveu o manuscrito ao autor pedindo informações e cover letter nova, prazo de 21 dias (cerca de 30/11, extensão de até 1 mês por plosone@plos.org).** Em 09/11 à noite o Fabiano salvou o rascunho; ele agora está em "Incomplete Submissions" (Action Links, Edit Submission), não mais em "Sent Back to Author". Pedido de OK enviado em 09/11: grupo "Artigo pred dengue" às 20:30 (José e Wilson) e e-mail ao Alexandre às 23:34 UTC, com pedido de revisão até a semana que vem para enviar até 30/11. Estado no Editorial Manager do PLOS ONE: Article Type, Section (Medicine and Health Sciences) e arquivos ok; Additional Information preenchida em parte (ver Próximos passos 2026-11-09). Não enviado ainda.

Histórico: submetido na PLOS NTD em 24/10/2026 às 09:48, manuscrito PNTD-D-26-02067 (o PNTD-S-26-02670 era o número provisório antes da aprovação). O Fabiano submeteu ele mesmo; grupo avisado.

## Próximos passos 2026-11-09 (PLOS ONE)
Feito nesta sessão: cover letter do PLOS ONE em `paper/submission/cover_letter_plosone.md` e `.docx` (números conferidos pelo `check_numbers.py`; "pre-registered" trocado por "fixed in advance", porque a regra foi fixada no repo e não em um registro oficial); LICENSE MIT adicionada ao repo; no formulário foram preenchidos subsection (Public health and epidemiology), competing interests, ética, data availability, copyright/dual publication ("No"), group authorship ("No"), funcionário dos EUA ("No") e preprint já postado ("No").
Falta, nesta ordem:
1. [Fabiano] Subir `cover_letter_plosone.docx` em Attach Files, no lugar de `DFP_cover_letter_2026-10-19.docx` (a do NTD). O Claude não alcança o seletor de arquivos.
2. [Fabiano] Marcar as 5 declarações da etapa Additional Information (autores concordam e cumprem autoria; Agradecimentos; padrões de dados e reporte; relação com manuscritos), a confirmação das figuras e, em Previous Interactions, "previamente submetido a outro periódico PLOS" (já marcado pelo Claude, conferir). O sistema de permissões barrou o Claude de marcar as de autoria. Antes, confirmar com José, Wilson e Alexandre.
3. [Fabiano] Decidir "PLOS posta no bioRxiv/medRxiv antes da revisão?" (no NTD foi "não postar").
4. [Fabiano] No campo Data Availability do formulário, trocar "pre-registered decision rule" por "pre-specified decision rule".
5. [Fabiano] Conferir valor da taxa do PLOS ONE e se o PLOS Fee Assistance vale; a carta do Alexandre e a declaração do Fabiano para isenção não foram achadas em `~/Desktop/DFP_submissao_PLOS/` (pasta inexistente em 09/11).
6. [Fabiano + Claude] Zenodo: ativar a integração GitHub no zenodo.org (login dele), criar o release e pôr o DOI em Data Availability. LICENSE já está no repo.
7. Atualizar `paper/plos/submission_fields.md` e `cover_letter.md` só se o PLOS ONE pedir; hoje eles descrevem o PLOS NTD.

## Objetivo
Artigo comparando o TimesFM 2.5 zero-shot com modelos treinados por cidade na previsão mensal de dengue em 8 capitais, horizonte de 12 meses, para a **PLOS Neglected Tropical Diseases**.

## Decisões de 04/10/2026 e por quê
- **Este repositório é o canônico.** O `fabianofilho/dengue-timeseries-skforecast` (benchmark v2 e LaTeX PLOS, tag `paper-v2`) fica arquivado. Os dois repositórios eram rascunhos do mesmo estudo com conclusões diferentes, e submeter os dois seria publicação duplicada. Da v2 vieram duas correções, portadas para cá.
- **Revista-alvo: PLOS NTD** (antes era RSBMT; a versão RSBMT fica como histórico).
- **Autores, nesta ordem:** Fabiano Novaes Barcellos Filho (LABDAPS/FSP/USP, correspondente, fabiano.filho@usp.br, ORCID 0000-0002-1491-2700), José Trajano, Wilson Falco e Alexandre Chiavegatto Filho (LABDAPS/FSP/USP, orientador). **Sem financiamento.** As afiliações de José e Wilson eles mesmos preenchem no .docx; nunca inventar.
- **Variantes log1p como emenda EXPLORATÓRIA** em `results/criterion.json`: foi decidida depois de ver resultados (os da v2), então não substitui o veredito confirmatório e o texto tem que dizer isso.
- **IC do sMAPE por janela inteira** (mesmo sorteio do critério, B = 10.000), no lugar do bootstrap iid das 1.428 previsões, que saía estreito demais.

## Decisões de 09/10/2026 e por quê
- **Uma fonte só para o manuscrito:** `paper/plos/manuscript_src.tex`. O texto vivia em dois lugares que divergiram: `paper/manuscript.tex` (parado em 23/09, com as 37 citações e os ICs antigos) e `scripts/build_docx.py` (o que os coautores revisaram, sem citação fora da Introdução e sem a regra de decisão no Methods). `scripts/build_plos.py` gera da mesma fonte o PDF de submissão (`build/plos/manuscript.pdf`, sem figuras, como a PLOS pede), os TIFF (`build/plos/figures/Fig1-10.tif`) e o .docx de revisão (`build/plos/manuscript_review.docx`, via pandoc, com figuras, citações e numeração resolvidas pelo .aux do PDF). Números entram por `\V{expr}` avaliado contra o `verified_numbers.json`; nada digitado.
- **Literatura restaurada e atualizada** (Sprint, Silva, Freitas, Palmer, Bannoud, Belo Horizonte), por decisão do Fabiano: o Wilson revisa e complementa em vez de escrever do zero.
- **Setor do José incluído** (London Institute for Healthcare Engineering, King's College London).
- **Repositório: GitHub público + Zenodo com DOI** (decisão do Fabiano). Abrir o repositório e gerar o DOI ficam para o OK final dele; até lá, `\pending` no texto e no `submission_fields.md`.
- **Aposentados (recuperáveis pelo git):** `paper/manuscript.tex`, `manuscript_rsbmt.tex`, `manuscript.md`, `supplementary.tex`, `submission/cover_letter_rsbmt.md`, `highlights.md`, `peer_review_checklist.md`, `scripts/build_docx.py`, `scripts/check_limits.py`. Sem S1 Appendix: a PLOS não limita tamanho e as 10 tabelas e 10 figuras estão no texto.
- **Correção encontrada no .docx de 06/10:** dizia que o TimesFM é o melhor por MAE em todas as cidades; em Brasília o melhor por MAE é o CatBoost (7 de 8). Agora o número é calculado e o `check_numbers.py` confere.
- **Mudanças de conteúdo em relação ao .docx de 06/10** (listadas no topo do .docx de revisão para os coautores): abstract no formato PLOS e liderado pelo veredito contra o baseline (~300 palavras, o limite); Author summary novo (192 palavras); Methods com regra de decisão, modelos globais e combinações; baseline logo depois do ranking nos Results; literatura restaurada; citações em todo o texto; título passa a nomear o baseline; funding/competing interests/CRediT foram para `paper/plos/submission_fields.md`.
- **Checagens:** `check_numbers.py` (fonte nova, 15 afirmações, os 56 ICs da Tabela 2, carta, literais proibidos como "Barcellos-Filho" e "Google DeepMind"), `check_artifacts.py` (PDF contra .docx), `check_credit.py` (lê `submission_fields.md`). `make paper` roda tudo. Teste de mutação feito: IC alterado e vitória por MAE alterada são acusados.

## Estado
- Confirmatório (critério de 23/09, RelMAE, inalterado): nenhum modelo bate o seasonal naive, 0 de 8 cidades. A sensibilidade em sMAPE concorda.
- Exploratório (log1p): também 0 de 8. RelMAE médio: TimesFM 0,829; CatBoost log 0,872 (1,134 na escala bruta). TimesFM tem o menor valor pontual em 5 de 8, mas contra as variantes log só 3 de 48 pares são confirmados (todos em Brasília), 0 contra o CatBoost log. Leitura: TimesFM comparável aos melhores treinados, não superior.
- `run_uncertainty.py` com escopo explícito: confirmatório e exploratório (`*_exploratorio_log*`) em arquivos separados; o confirmatório reproduz o commitado (ruído < 1e-11 entre Mac e Windows).
- [até 06/10] `build_docx.py` (aposentado em 09/10) gerava o .docx de revisão com a autoria nova, `[PENDING]` nas afiliações de José e Wilson, Métodos e Resultados exploratórios (Tabela 10) e "comparable, not better". Cópias no Drive (`Labs/Dengue Time Series/`, como .docx): versão de 04/10 sem afiliações (id 1BXD-CfJP197kYml5GUrl74OrJRmElaOY, a que foi ao grupo) e versão de 05/10 com afiliações (id 12__dIaNJFzDEYkj1S4z7ls4TyiMHQaDy, linkada na Documentação do projeto). Versão nova não sobrescreve a anterior. A versão de 05/10 foi enviada ao grupo em 05/10 às 21:37, pedindo ao José que confirme a afiliação.
- Documentação do projeto no Drive (Google Doc 1iJsELmCIHUxL5WLn2fRol_Lhf45yq1xtoCmrKRYbQbQ) atualizada em 06/10: link para a versão de 06/10, item de Estado com a intro do Wilson e a confirmação do José, pendência de afiliação removida.
- Versão de 06/10 do .docx (com a Introduction do Wilson; md5 cc9490d3a6ac8c3a3faed910e64f51c6) no Drive (id 11SoDdZ11lw238Op1U2OPyRJLfLuul7yv) e enviada ao grupo em 06/10 às 06:41 pelo Fermes (status ok em ver_envios), com aviso de que o número da OMS está PENDING e de que a ref. 5 (TimesFM-3) ficou de fora.
- LAB-135 (05/10): comentário registrando que o critério de 23/09 (commit 0f7fdd6, fixado 4 min antes da primeira rodada) resolve o bloqueio para a publicação de dengue. A issue já estava Done pelo lado do OPT.
- 05/10 07:10: mensagem com as decisões, o deck (`scripts/build_deck.py` gera `build/DFP_deck_pipeline_AAAA-MM-DD.pdf`, 11 slides, números do verified_numbers) e o .docx de revisão enviados ao grupo de WhatsApp "Artigo pred dengue" (José e Wilson) pelo Fermes. O Alexandre não está no grupo; o Fabiano fala com ele. O grupo tem 3 participantes, mas a busca só identificou o Wilson pelo nome: confirmar que o José recebeu. Os arquivos enviados ficaram em `/opt/fermes-mcp/uploads` na VPS.
- Remoto em dia em 24/10 (sessão encerrada depois da submissão). Próxima sessão: `git fetch` antes de tudo, `/zap grupo` para ler o que chegou desde o aviso da submissão (24/10), e conferir no Gmail ou no Editorial Manager se o status passou a "With Editor" ou se a revista pediu ajuste nos arquivos.

## Retorno do grupo (05/10, lido na Evolution API)
Só o Wilson escreveu; o José não se manifestou no grupo (o Wilson mandou a afiliação dele).
- **Afiliações (enviadas pelo Wilson às 19:41):**
  - Wilson Falco: Faculdade de Medicina de Catanduva, São Paulo, Brazil.
  - José Trajano Feitosa Filho (nome completo): King's College London, London, United Kingdom. **Confirmado pelo José em 06/10 00:00.** Setor London Institute for Healthcare Engineering incluído em 09/10 (decisão do Fabiano). Contatos dos coautores ficam na memória do projeto, não aqui.
- **Enquadramento:** o Wilson achou o reframe "bom, mais robusto" e a Discussion boa.
- **Tipo de artigo:** o Wilson perguntou o formato (está olhando as guidelines da PLOS NTD). O Fabiano respondeu que a Introduction deve ser curta, um parágrafo só.
- **Introdução:** o Wilson redigiu um parágrafo novo (18:36), com referências [1], [2], [3] e [5]. Antes de usar: conferir na fonte o número "5,421,759 cases and 4,066 deaths worldwide in 2025 [1]" (abrangência e ano), achar a referência [4] que falta na numeração, e alinhar a última frase com o texto atual ("six purpose-trained models" bate com os 7 modelos: 6 treinados + TimesFM).
- **Discussion:** o Wilson se ofereceu para acrescentar referências de benchmarking e comparação com outros estudos brasileiros. O Fabiano autorizou ("pode mexer sim").
- **06/10 00:11:** o Wilson mandou `DFP_introducao_referencias_2026-10-05.docx` (baixado pela Evolution para `build/coautores/`, fora do git): a Introduction de um parágrafo, agora com citações [1] a [4], e 5 referências. Ele também achou bom o parágrafo da escala log e sugeriu referenciar mais os métodos e talvez acrescentar um parágrafo.
- **Incorporado em 06/10 no `build_docx.py`:** seção INTRODUCTION entre Abstract e Methods, com o texto do Wilson (contagens de modelos e cidades e o período vêm do verified_numbers; o período ficou "February 2010 to November 2024") e seção REFERENCES com as 4 citadas em Vancouver. A ref. 4 (Das) segue a versão publicada (ICML 2024), não o preprint. A entrada `WHO2025dengue` foi para o `references.bib`.
- **Não incorporado:** a ref. 5 do Wilson (Jain e Sen, blog do TimesFM-3, Google Research, 31/08/2026; a página existe) não é citada no texto. Caberia na limitação de checkpoint único ou junto de "sem covariáveis", já que o TimesFM-3 aceita covariáveis. Decidir com o Wilson.
- **A conferir:** o número da OMS (5.421.759 casos e 4.066 óbitos em 2025) foi lido pelo Wilson no painel da OMS em 05/10/2026. O painel é ao vivo e não foi reproduzido aqui; um informe da OMS fala em mais de 5 milhões de casos e mais de 3.000 óbitos até o início de dezembro de 2025, o que é coerente. Ficou `[PENDING]` no .docx.

- **06/10 depois do envio da versão de 06/10 (lido em 07/10):** o Wilson reagiu e disse que "mais tarde" vê o ponto do número da OMS e da ref. 5. Sobre o repositório: "pessoalmente tanto faz", e lembrou que o GitHub rende visualizações; a decisão fica com o Fabiano (sugestão: GitHub público com arquivamento no Zenodo pela integração, para citar DOI). Duas mensagens dele às 12:34 e 12:41 não são legíveis pela Evolution (provavelmente visualização única ou enquete): conferir no celular. O José não se manifestou depois da confirmação da afiliação.

Comunicação: grupo de WhatsApp "Artigo pred dengue" (conectado na /zap em 07/10).

- **11/10 19:33:** versão de 11/10 do .docx de revisão (gerada pelo `build_plos.py` no commit a742390; md5 45e741c8a8e7fbdfacebafe1c4ce1683) no Drive (`Labs/Dengue Time Series/DFP_manuscrito_revisao_coautores_2026-10-11.docx`, id 1djcKq3DzdGR6lpdAg-XyDLcNLrkwxeuT) e enviada ao grupo pelo Fermes (status ok), com a lista do que mudou, o pedido ao Wilson (literatura e número da OMS), a correção do MAE, a afiliação do José, a decisão GitHub + Zenodo e os papéis do CRediT no texto para cada um conferir. A Documentação do projeto no Drive foi atualizada em 11/10 (link da versão de 11/10, setor do José, item de Estado sobre o template PLOS e pendências refeitas).

- **Retorno do grupo, 11 a 14/10 (lido em 14/10; arquivos em `build/coautores/2026-10-14_wilson/`, fora do git):**
  - 11/10: o Wilson ofereceu passar o texto no Paperpal (pago por ele) e fazer um resumo visual no Mind the Graph, que a PLOS não exige. O Fabiano disse que fala com o Alexandre nesta semana e que talvez o lab banque (inferido: a taxa de publicação).
  - 14/10 01:46: o Wilson mandou dois resumos visuais. Os números conferem com o verified_numbers (0/8, RelMAE 0,665 a 0,961, DM no máximo 3/12, 7/8, 74,6% contra 85,0%, 4/8, 79.968, 178 meses). A versão 1 (azul, com take-home completo e crédito NIAID BioArt) é a mais fiel; a versão 2 (vermelha) deixa de fora, no destaque final, que nenhum modelo bateu o baseline. As duas usam travessão no título e na data.
  - 14/10 01:47 e 01:52: relatórios do Paperpal sobre a versão de 11/10. Similaridade 2% (17 fontes da internet, todas abaixo de 1%; não mapeei quais trechos). Detecção de IA: 5% no geral (1% "AI-written", 68 palavras; 7% misto; 80% humano). O Wilson acha esses detectores pouco confiáveis e usa o Paperpal mais para plágio e gramática.
  - O Wilson vai terminar de conferir a Discussion e a Introdução e avisar. Ele está montando no Claude Code um cruzamento das referências (baixa os PDFs e confere contra o texto); isso cobre a lacuna das afirmações sobre os estudos de outros grupos, que vieram do texto de 23/09 sem reconferência.
  - O José segue sem se manifestar desde 06/10.
- **14/10, defeito corrigido no .docx de revisão:** o pandoc escrevia `\cmidrule(lr){4-7}` como texto dentro das tabelas 1, 3 e 5 ("4-7 (lr)8-10"); a versão de 11/10 que foi ao grupo tem esse resíduo. `build_plos.py` agora remove as regras parciais antes do pandoc. O PDF de submissão não tinha o problema.

- **14/10, conferência da literatura nas fontes** (`paper/plos/verificacao_literatura_2026-10-14.md`): 6 afirmações herdadas do texto de 23/09 não conferem (Fang2024 e Chen2025rj sobre árvores contra paramétricos, Sebastianelli2024, Chen2025lstm, Barcellos2024, Lau2026foundation) e 7 são parciais (Leung2023 e Roster2022 na intro do Wilson, Sprint "prospective", Bannoud, Palmer, GurgelGoncalves2024, Siqueira2022). Correções aplicadas em 14/10. Resumo de uma página para o Alexandre em `build/plos/resumo_alexandre_2026-10-14.docx`.

- **19/10, versão final para submissão:** o Wilson (19/10) conferiu as normas (sem limite de palavras; pedem título curto, que já existe), sugeriu tirar o TRIPOD, achou a Discussion pronta e vai conferir a formatação das referências; em 14/10 ofereceu submeter se tiver um Drive com os arquivos. Com o "pode seguir" do Fabiano: (1) número da OMS trocado pelo relatório publicado (WER 2025;100(52):665-78, chave `WHO2025wer`: 14.434.584 casos e 11.201 óbitos em 2024; Brasil mais de 10 milhões e 6.321), conferido na página da OMS; (2) TRIPOD+AI tirado dos Métodos (três menções); (3) a pendência do DOI virou a frase "available at GitHub e will be archived on Zenodo". Zero pendências no texto; checagens passam. Pacote em `Labs/Dengue Time Series/submissao_PLOS_NTD_2026-10-19/` (PDF, 10 TIFF, cover letter e campos em .docx, .docx de revisão). **Antes de submeter, o repositório precisa estar público** (o texto já diz que está); decisão do histórico do git ainda com o Fabiano.
- **22/10 17:32:** versão final (.docx de 19/10, md5 d55091d7) enviada ao grupo pelo Fermes (status ok): TRIPOD fora, OMS pelo WER, título curto, pedido ao Wilson para submeter com o Fabiano como correspondente e avisar antes do submit (para abrir o repositório). A pasta de submissão AINDA NÃO está compartilhada com o Wilson: o compartilhamento pelo conector do Drive foi bloqueado pelo modo automático; o Fabiano compartilha à mão (o e-mail do Wilson, editor).

## Próximos passos
**Submetido em 24/10/2026 (o Fabiano submeteu ele mesmo):**
- E-mails do Editorial Manager (Gmail, 24/10): 09:42 PDF pronto para aprovação; 09:48 confirmação de recebimento e número **PNTD-D-26-02067**. Próximo status esperado: "With Editor" ou "Editor Invited", depois da checagem técnica dos arquivos (a revista pode pedir ajustes).
- Conteúdo submetido: Research Article, seção Virus; 12 arquivos (cover letter, PDF do manuscrito de 19/10, Fig 1 a 10 em TIFF); 4 autores com afiliação, CRediT e o Fabiano como correspondente; sem financiamento e sem conflitos; Data Availability com GitHub + Zenodo; preprint "não postar" (o medRxiv exigiria aprovação declarada de todos os coautores); publicação antecipada Yes; revisor sugerido Matheus Coradini (USP).
- Taxa: aceite da cobrança registrado no sistema em 24/10 às 08:37. Isenção (PLOS Fee Assistance, formulário da Alchemer) NÃO enviada até 24/10: nenhum e-mail sobre ela. Documentos prontos em `~/Desktop/DFP_submissao_PLOS/`: carta do Alexandre como orientador (precisa ler e assinar) e declaração do próprio Fabiano (assinar e exportar em PDF).
- Grupo avisado em 24/10 pelo Fermes (status enviado) com o número e o próximo passo da revista.
- Repositório público desde 23/10, sem LICENSE (sugerido MIT, esperando OK).

**Pendências (lista de 22/10, revista em 24/10):**
- a. [Fabiano, opcional depois da submissão] Compartilhar `Labs/Dengue Time Series/submissao_PLOS_NTD_2026-10-19/` (Drive id 14bbW97HJz7IIscYe_ON4sb3963ECxPsi) com o e-mail do Wilson, editor. O conector do Drive foi bloqueado pelo modo automático ao tentar.
- b. [feito 23/10] Repositório aberto com o histórico. [Fabiano + Claude] Falta: release no GitHub com Zenodo e o DOI no campo de disponibilidade (pode ser atualizado depois).
- c. [feito 24/10] Submetido pelo Fabiano (PNTD-D-26-02067).
- d. [Fabiano] Alexandre: recebeu só a versão de 11/10 por e-mail; levar a final (a submetida) na próxima conversa e pedir que assine a carta da isenção da taxa, se o Fabiano for por esse caminho.
- e. José: sem resposta desde 06/10.

0. [feito 14/10, com OK do Fabiano] **Correções da literatura** aplicadas no `manuscript_src.tex` (12 trechos; Codeco2018 mantido). As checagens passam. A caixa da cópia de revisão lista o que mudou desde 11/10, inclusive as duas frases da introdução do Wilson (Leung2023, Roster2022) para ele aprovar. Versão de 14/10 (md5 d6e3dde4) no Drive (`DFP_manuscrito_revisao_coautores_2026-10-14.docx`) e enviada ao grupo em 14/10 às 14:40 pelo Fermes (status ok), com o resumo das correções, o pedido ao Wilson sobre as duas frases da introdução e o retorno sobre os resumos visuais (preferência pela versão azul, trocar travessões). Documentação do projeto no Drive atualizada em 14/10 (link da versão de 14/10, item de Estado, pendência 1 refeita).
1. **Coautores:** [enviado ao grupo em 11/10] esperar o retorno do José e do Wilson (literatura, número da OMS, CRediT). **Alexandre:** recebeu em 14/10 às 20:53, por e-mail (combo com CPT/IJF e OPT/CSP, Gmail msg 1a13cd57a8aac6fd), a versão de **11/10** (md5 45e741c8), não a de 14/10: a sessão do e-mail não viu as correções da literatura feitas à tarde. **Decisão do Fabiano (14/10, 21h): não reenviar agora**; o Alexandre fica com a de 11/10 e recebe a versão atual quando houver o próximo contato (resposta dele ou a reunião de quarta). Arquivos de 14/10 prontos em `~/Downloads/Email_Alexandre_2026-10-14_dengue/`. O e-mail pede a ele que confirme o CRediT. Ler o grupo: `/zap grupo`.
2. **Número da OMS** (`\pending` na Introdução): o Wilson confere no painel; se não voltar, trocar pelo informe da OMS (mais de 5 milhões de casos e mais de 3.000 óbitos em 2025).
3. **Repositório público + Zenodo:** antes de abrir, limpar o que ainda for pessoal (o histórico tem e-mails dos coautores no PROGRESS desde o commit 2ac64d6; recomendação: manter o histórico, porque ele prova a ordem dos commits do critério; confirmar com o Fabiano). Depois, release no GitHub com a integração do Zenodo, DOI no Methods (`\pending`) e no `submission_fields.md`.
4. **CRediT:** confirmar os papéis com José, Wilson e Alexandre (Alexandre hoje só com Supervision e revisão).
5. **Submissão:** taxa e Fee Assistance conferidos no navegador (as páginas recusaram acesso automatizado; US$ 2.670 é dado indireto); ORCID do autor correspondente no sistema; subir PDF, TIFF e carta conforme `paper/plos/submission_fields.md`.
6. Opcional: a ref. 5 do Wilson (blog do TimesFM-3) e a `McGough2021` (no .bib, não citada).
7. Opcional: checklist TRIPOD+AI como S1 (a PLOS não exige para este tipo de estudo).

Para reenviar material ao grupo: `make paper PYTHON=.venv/bin/python` (ou `python scripts/build_plos.py`) e `build_deck.py`; copiar por scp (root) para `/opt/fermes-mcp/uploads` com dono `automacoes`, e mandar pelo Fermes só depois do OK do Fabiano.

## Restrições
- Números só por script (`paper/verified_numbers.json`, `build_paper_assets.py`); nada digitado.
- Commit local por etapa; **push só com OK do Fabiano**.
- Ambiente: `.venv` com Python 3.12, os pins de `requirements.txt` e, para o TimesFM, `torch==2.8.0` + timesfm no commit `8a755c9` (`requirements-optional.txt`). Com torch 2.14 e timesfm 3.x o LightGBM dá segfault no macOS ARM.
- Toda contagem "por cidade" depende de quais modelos estão no CSV: o conjunto confirmatório é o de `criterion.json`, nunca o CSV inteiro.

## Descartado
- Afirmar superioridade do TimesFM ("7 de 8"): depende do conjunto comparado e não sobrevive aos modelos treinados em log.
- Submeter o manuscrito do repo `dengue-timeseries-skforecast`.
- RSBMT como revista-alvo.

## Estado de 2026-11-13 (revisão de linguagem MERGEADA na main, depois do ok do Fabiano)
- Edições do Alexandre (docx de 10/11) aplicadas na `main` (f4d020f). Revisão de linguagem científica (32 mudanças, conferência em `build/plos/revisao_linguagem_2026-11-13.docx`) está na branch `revisao-linguagem` (c88e04e), aguardando o "ok" do Fabiano; merge só depois.
- Falta antes de subir o manuscrito no PLOS ONE (regras conferidas em journals.plos.org/plosone/s/submission-guidelines em 13/11): (1) abstract tem cerca de 304 palavras e o limite é 300 (a frase nova do Alexandre passou do limite); (2) o PLOS ONE não lista Author Summary, e o manuscrito tem um de 202 palavras (tirar da versão PLOS ONE); (3) por conferir se o abstract estruturado (Background/Methodology/Conclusions) é aceito ou deve virar parágrafo único.
- Pedido do Alexandre ainda sem resposta: explicar por que as 8 capitais foram escolhidas (critério não documentado no repo).
- Aprovação dos coautores e Zenodo/DOI continuam pendentes; a taxa e o pedido de isenção entram em campo próprio do sistema, nunca na cover letter.
- 13/11, feito: revisão de linguagem mergeada; abstract cortado para 295 palavras (limite 300); Author summary removido (PLOS ONE não o tem) e `check_artifacts.py` não o exige mais. PDF novo em `build/plos/manuscript.pdf` (não é o que está no sistema do PLOS ONE). Resta: abstract estruturado ou parágrafo único (por conferir), as 8 capitais, OK dos coautores, subir manuscrito e cover letter, declarações, Zenodo.

## Estado de 2026-11-29 (lembrete do PLOS ONE e cover letter revista)
- 28/11: o PLOS ONE mandou lembrete (EMID 5b41f9675feb000d): concluir a submissão em 14 dias ou pedir extensão única de até 30 dias; passado o prazo, retiram o manuscrito. O e-mail de 09/11 dava 21 dias (30/11). Os dois prazos não batem; na dúvida, submeter ou pedir extensão a plosone@plos.org até 30/11.
- 29/11: `paper/submission/cover_letter_plosone.md` e `.docx` revistos (commit 89ecc09, com o ok do Fabiano). Mudou: período exato no lugar de "fifteen years"; parágrafo "How it relates to previously published work" agora cita o Sprint 2024 (Araujo et al., PNAS 2026) e as diferenças de desenho; frase nova dizendo o que mudou desde a versão do NTD (linguagem, sem Author summary, abstract abaixo de 300 palavras; dados, análises e resultados iguais, conferido: `verified_numbers.json` e `results/` sem commit desde 19/10). Os 5 números da carta batem com o `verified_numbers.json` (conferência avulsa: o `check_numbers.py` só lê a `cover_letter.md` do NTD). O .docx sai com `pandoc -f markdown-smart ... --reference-doc=build/plos/reference.docx` (sem `-smart` o pandoc põe aspas curvas).
- 29/11, com o "sim, troca" do Fabiano: "pre-registered" virou "pre-specified" no `manuscript_src.tex` (3 pontos), no `build_paper_assets.py` (legendas das Tabelas 2, 8, 9 e 10 e título da Fig 10) e no Data Availability do `submission_fields.md`. `make paper` rodou com 0 problemas; o diff só tem a troca do termo; abstract segue com 295 palavras. Commit 0ca4be1, só com a Fig 10 entre as figuras; push feito em 29/11 com o ok do Fabiano (origin/main em 27c4984). Para o PLOS ONE sobem `build/plos/manuscript.pdf` e `build/plos/figures/Fig10.tif` novos (as Figs 1 a 9 foram regeneradas sem mudança de texto; no git aparecem modificadas pela regeneração).
- 29/11, 16:00 UTC, com o ok do Fabiano: pedido de extensão enviado de fabiano.filho@usp.br a plosone@plos.org (assunto "Extension request: transferred submission from PLOS NTD (PNTD-D-26-02067)"), pedindo novo prazo até 30/12/2026, com o motivo de aguardar a aprovação dos coautores, sem cópia para eles. Falta a revista confirmar a data; até a confirmação, o prazo que vale é o de 30/11.
- 29/11, 17:04 UTC, com o ok do Fabiano: e-mail ao Alexandre enviado da conta pessoal na conversa "Artigo da dengue: transferência do PLOS NTD para o PLOS ONE" (entregue), com o PDF de 29/11 e a carta da isenção (Fee Assistance, com data e assinatura em branco) em anexo. Pede o de acordo com a versão e a ordem de autoria, a carta assinada em PDF e o aval para tentar a isenção antes de trocar de revista (ele sugeriu o acordo Capes em 10/11), resposta até 04/12. Mensagem ao grupo (José e Wilson) rascunhada na conversa, NÃO enviada: sai pelo Fermes só depois do ok do Fabiano e de ler o grupo.
- 29/11, 14:19 (BRT), com o ok do Fabiano e o código do Fermes: lido o grupo "Artigo pred dengue" (José "Ok!" e Wilson "Ok" em 09/11, para a versão de 24/10, sem mudança de conteúdo; nada sobre o artigo depois). Enviado ao grupo o aviso do que mudou desde 24/10 (correções do Alexandre, revisão de linguagem, abstract de 295 palavras sem Author summary, pre-specified, cover letter nova; dados e resultados iguais) com `DFP_manuscrito_revisao_coautores_2026-11-29.docx` (md5 7da42daa; a caixa inicial dele ainda lista as mudanças desde 14/10, não desde 24/10), pedindo novo ok até 04/12. Falta: respostas de José, Wilson e Alexandre, e a confirmação da extensão pela PLOS One.
- Continua pendente da lista de 13/11: OK dos coautores (a carta afirma "all authors have approved it"), subir o PDF de 29/11, a Fig 10 e a carta no sistema, declarações, abstract estruturado ou parágrafo único, critério das 8 capitais, Zenodo.

## Estado de 2026-12-12 (prorrogação confirmada)
- O Fabiano conferiu na caixa da USP: o PLOS ONE **confirmou a prorrogação até 30/12/2026**. Esse é o prazo que vale agora.
- O Alexandre ainda não respondeu o e-mail de 29/11. Em 11/12 ficou um rascunho de cobrança no mesmo fio, na conta pessoal do Fabiano, para ele revisar e enviar.
- **Critério das 8 capitais** (pergunta do Alexandre), conferido em 12/12:
  - A lista está igual desde o primeiro commit (7ceed7f, 04/03/2026), em `scripts/fetch_infodengue.py`, e o repositório não registra por que foi escolhida.
  - No Censo 2022 (`ibge_populacao` do OmniSUS), as 8 capitais são as **7 mais populosas** (São Paulo, Rio, Brasília, Fortaleza, Salvador, Belo Horizonte, Manaus) **mais Recife, que é a 9ª**. Curitiba, a 8ª, e a região Sul ficaram de fora.
  - O texto já diz que a amostra cobre 4 das 5 macrorregiões.
  - Falta o Fabiano dizer o motivo real (por exemplo, baixa transmissão em Curitiba até 2023, ou representar o Nordeste). Sem isso, o Methods só pode descrever o conjunto, nunca afirmar uma intenção.
- Para submeter até 30/12, na ordem:
  1. Ok do Alexandre.
  2. Frase sobre as 8 capitais no Methods.
  3. Abstract estruturado ou parágrafo único.
  4. Subir o PDF de 29/11, a Fig 10 e a cover letter.
  5. Marcar as declarações.
  6. Zenodo e DOI.
