Dear Editors,

Please consider our manuscript, "Zero-shot foundation model versus purpose-trained models for dengue forecasting in eight Brazilian state capitals: A rolling-origin benchmark against a seasonal naive baseline", for publication in Acta Tropica as an original research article.

**The question.** Dengue forecasting studies often compare models with each other and not with a simple seasonal benchmark. We tested whether any model improves on repeating last year's counts, with \V{v['n_predictions_total']:,} rolling-origin forecasts, twelve months ahead, and a decision rule fixed in the project repository before the comparison was run.

**What we found.** No model beat the seasonal naive forecast in any city under that rule. The best model's mean absolute error relative to the naive forecast ranged from \V{v['baseline']['relmae_range'][0]} to \V{v['baseline']['relmae_range'][1]}, but the improvement was not consistent across horizons. TimesFM 2.5, a foundation model never trained on local data, was comparable to the best models trained city by city (mean relative error \V{v['exploratory_log']['mean_relmae']['timesfm']:.3f} against \V{v['exploratory_log']['mean_relmae']['catboost_log']:.3f} for CatBoost fitted on log counts, in an exploratory analysis).

**Why it matters beyond Brazil.** The data are Brazilian, but the question is not local. Brazil reported over 10 million of the 14.4 million dengue cases notified to the World Health Organization in 2024, and the eight cities span four of its five macroregions, with case counts that differ by more than an order of magnitude. Two results are relevant to other endemic countries that hold monthly case series: a ranking among models can be compatible with none of them being useful, and a pre-trained model was comparable to models trained city by city, which matters most where modelling capacity is scarce.

**Fit with the journal.** The study addresses the epidemiology and mathematical modelling of a vector-borne tropical disease, with direct implications for public health planning.

All data are public, and the code that regenerates every table, figure and number is openly available. The manuscript is not under consideration elsewhere, all authors have approved it, and the authors declare no competing interests. The study received no specific funding.

Sincerely,

Fabiano Novaes Barcellos Filho, on behalf of all authors\
Laboratório de Big Data e Análise Preditiva em Saúde (LABDAPS), Faculdade de Saúde Pública, Universidade de São Paulo\
fabiano.filho@usp.br, ORCID 0000-0002-1491-2700
