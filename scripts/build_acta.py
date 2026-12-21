"""
Monta o pacote de submissao da Acta Tropica (Elsevier) em build/acta/.

O corpo do texto (Introduction ate Conclusion) vem de paper/plos/manuscript_src.tex, a
mesma fonte da versao PLOS, sem copia. So o que a Elsevier pede diferente mora em
paper/acta/: pagina de titulo e abstract de ate 250 palavras (front.tex), declaracoes
(back.tex), highlights e carta. Os numeros entram por \\V{...}, como em build_plos.py.

  build/acta/manuscript.docx           fonte editavel para submeter (PDF nao e aceito)
  build/acta/manuscript.pdf            a mesma versao, para leitura
  build/acta/manuscript_coautores.docx com as figuras no texto
  build/acta/figures/Figure_N.pdf      vetoriais, na ordem do texto
  build/acta/graphical_abstract.pdf    e .png
  build/acta/highlights.docx, cover_letter.docx

Uso:
    PYTHONPATH=src python scripts/build_acta.py
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.shared import Cm, Pt, RGBColor

import build_plos as bp

ACTA = bp.PAPER / "acta"
OUT = bp.ROOT / "build" / "acta"


def corpo() -> str:
    src = (bp.PLOS / "manuscript_src.tex").read_text(encoding="utf-8")
    ini = src.index("\\section*{Introduction}")
    fim = src.index("\\section*{Acknowledgments}")
    return src[ini:fim]


def fonte() -> str:
    # a Elsevier pede secoes numeradas; abstract e declaracoes ficam sem numero
    txt = re.sub(r"\\(sub)?section\*\{", lambda m: f"\\{m.group(1) or ''}section{{", corpo())
    txt = txt.replace("Fig~\\ref", "Fig.~\\ref")
    partes = [(ACTA / f"{n}.tex").read_text(encoding="utf-8") for n in ("preamble", "front", "back")]
    return partes[0] + partes[1] + txt + partes[2]


def docx_do_tex(tex: str, bbl: str, cites: dict, labels: dict, nome: str) -> None:
    refs = re.sub(r"\\begin\{thebibliography\}\{[^}]*\}",
                  lambda m: "\\section*{References}\n\\begin{enumerate}", bbl)
    refs = re.sub(r"\\bibitem\{[^}]+\}", lambda m: "\\item", refs)
    refs = refs.replace("\\end{thebibliography}", "\\end{enumerate}")
    tex = bp.resolve_for_docx(tex.replace("\\bibliography{references}", refs), cites, labels)
    tex = re.sub(r"\\textbf\{Fig (\d+)\.\}", r"\\textbf{Fig. \1.}", tex)
    # figura so com legenda: o pandoc a embrulha numa tabela; aqui vira paragrafo
    tex = re.sub(r"\\begin\{figure\}\[!h\]\n(\\caption.*?)\\label\{[^}]*\}\n\\end\{figure\}",
                 lambda m: "\n" + bp._arg(m.group(1), len("\\caption"))[0] + "\n", tex, flags=re.S)
    arq = OUT / f"{nome}.docx.tex"
    arq.write_text(tex, encoding="utf-8")
    subprocess.run(["pandoc", arq.name, "-f", "latex-smart", "-t", "docx", "--number-sections",
                    "--reference-doc", str(bp.reference_docx()), "-o", f"{nome}.docx"],
                   cwd=OUT, check=True)
    bp.postprocess_docx(OUT / f"{nome}.docx")
    d = Document(OUT / f"{nome}.docx")
    for s in d.styles:
        if s.name.startswith("Heading"):
            s.font.color.rgb = RGBColor(0, 0, 0)
    d.save(OUT / f"{nome}.docx")


def texto_curto(nome: str, v: dict) -> None:
    """highlights e carta: markdown com \\V{...} para .md renderizado e .docx de 11 pt."""
    md, pend, _ = bp.render((ACTA / f"{nome}.md").read_text(encoding="utf-8"), v, "submit")
    if pend:
        raise SystemExit(f"{nome}: pendencia no texto: {pend}")
    (OUT / f"{nome}.md").write_text(md, encoding="utf-8")
    subprocess.run(["pandoc", f"{nome}.md", "-f", "markdown-smart", "-o", f"{nome}.docx"],
                   cwd=OUT, check=True)
    d = Document(OUT / f"{nome}.docx")
    for s in d.sections:
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2.2)
    for st in ("Normal", "Body Text", "First Paragraph", "Compact"):
        d.styles[st].font.name = "Times New Roman"
        d.styles[st].font.size = Pt(11)
        d.styles[st].paragraph_format.space_before = Pt(0)
        d.styles[st].paragraph_format.space_after = Pt(6)
    d.save(OUT / f"{nome}.docx")


def graphical_abstract(v: dict) -> None:
    """RelMAE do melhor modelo de cada cidade com IC95, os mesmos dados da figura fig10_baseline."""
    import build_paper_assets as ba

    plt = ba.plt
    ba.setup_style()
    plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"]})
    verd = ba.load_city_verdicts()
    b = v["baseline"]
    nome = {"Sao Paulo": "São Paulo", "Brasilia": "Brasília"}
    ordem = sorted(verd, key=lambda c: verd[c]["relmae_do_melhor"])
    fig = plt.figure(figsize=(7.2, 3.7))
    ax = fig.add_axes((0.56, 0.17, 0.41, 0.60))
    for i, c in enumerate(ordem):
        x = verd[c]
        item = next(k for k in x["veredito"]["contra_baseline"]
                    if k["modelo"] == x["melhor_por_relmae"])
        lo, hi = (1 + float(k) for k in item["ic95_modelo_menos_baseline"].strip("[]").split(","))
        ax.plot([lo, hi], [i, i], color="#1565c0", lw=2, solid_capstyle="round", zorder=2)
        ax.plot(x["relmae_do_melhor"], i, "o", ms=8, color="#1565c0", mec="white", mew=1.2, zorder=3)
    ax.axvline(1, color="0.15", lw=1.4, zorder=1)
    ax.text(1.0, -0.95, "repeating last year (seasonal naive) = 1", ha="right", va="bottom", fontsize=9, color="0.15")
    ax.set_yticks(range(len(ordem)), [nome.get(c, c) for c in ordem], fontsize=10)
    ax.set_ylim(len(ordem) - 0.5, -0.8)
    ax.set_xlabel("Relative error of the best model\n(relative MAE, 95% bootstrap interval)", fontsize=9)
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0)
    fig.text(0.02, 0.93, "Do dengue forecasting models beat repeating last year's counts?",
             fontsize=13.5, fontweight="bold", va="center")
    c = b["criterion"]
    y = 0.79
    for grande, peq in (
        (f"{v['n_cities']} capitals", f"Brazil, monthly cases, {v['horizon_months']} months ahead\n"
                                      f"{v['n_predictions_total']:,} rolling-origin forecasts"),
        (f"{b['cities_where_any_model_beats_baseline']} of {b['cities_total']} cities",
         "where any model met the pre-specified rule:\n"
         f"tests rejected at {b['max_dm_horizons']} of {c['n_horizontes']} horizons at most, "
         f"{c['min_horizontes']} needed"),
        ("No local training", "TimesFM (zero-shot) was comparable to\nthe best city-trained models"),
    ):
        fig.text(0.02, y, grande, fontsize=15, fontweight="bold", color="#1565c0", va="top")
        fig.text(0.02, y - 0.085, peq, fontsize=8.6, color="0.2", va="top", linespacing=1.35)
        y -= 0.265
    for ext in ("pdf", "png"):
        fig.savefig(OUT / f"graphical_abstract.{ext}", dpi=300, bbox_inches=None)
    plt.close(fig)


def main() -> None:
    v = json.loads((bp.PAPER / "verified_numbers.json").read_text(encoding="utf-8"))
    OUT.mkdir(parents=True, exist_ok=True)
    bp.OUT = OUT  # reference_docx grava aqui, nao em build/plos
    for f in (bp.PLOS / "plos2025.bst", bp.PAPER / "refs" / "references.bib"):
        shutil.copy(f, OUT / f.name)

    src = fonte()
    sub, pend, figs = bp.render(src, v, "submit")
    tex = OUT / "manuscript.tex"
    tex.write_text(sub, encoding="utf-8")
    bp.tectonic(tex)
    bbl = (OUT / "manuscript.bbl").read_text(encoding="utf-8")
    tex.write_text(sub.replace("\\bibliography{references}", bbl), encoding="utf-8")
    bp.tectonic(tex)
    cites, labels = bp.aux_maps(OUT / "manuscript.aux")
    for n, rot in enumerate(re.findall(r"\\plosfig\{[^}]*\}\{([^}]*)\}", src), 1):
        if labels.get(rot) != str(n):
            raise SystemExit(f"{rot} e a figura {n} na fonte mas Fig {labels.get(rot)} no PDF")

    docx_do_tex(sub, bbl, cites, labels, "manuscript")
    docx_do_tex(bp.render(src, v, "review")[0], bbl, cites, labels, "manuscript_coautores")

    dest = OUT / "figures"
    dest.mkdir(exist_ok=True)
    for n, arq in enumerate(figs, 1):
        shutil.copy(bp.PAPER / "figures" / f"{arq}.pdf", dest / f"Figure_{n}.pdf")
    texto_curto("highlights", v)
    texto_curto("cover_letter", v)
    graphical_abstract(v)
    print(f"escrito build/acta: {len(cites)} referencias, {len(figs)} figuras")
    for p in pend:
        print(f"  [AVISO] pendencia no texto: {p}")


if __name__ == "__main__":
    main()
