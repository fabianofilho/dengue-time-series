"""
Confere o pacote da Acta Tropica em build/acta/ contra as regras da revista (guide for
authors lido em 21/12/2026) e contra paper/verified_numbers.json.

Uso (depois de scripts/build_acta.py):
    python scripts/check_acta.py
"""
from __future__ import annotations

import json
import re
import sys

import docx
import pymupdf
from PIL import Image

import build_acta as ba
import build_plos as bp
import check_numbers as cn
from check_artifacts import normalise

OUT = ba.OUT


def palavras(tex: str) -> int:
    """Texto sem tabelas, legendas e equacoes, como a revista conta."""
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    for env in ("table", "figure"):
        tex = re.sub(rf"(?s)\\begin\{{{env}\}}.*?\\end\{{{env}\}}", " ", tex)
    tex = re.sub(r"(?s)\\\[.*?\\\]", " ", tex)
    tex = re.sub(r"\\(cite|ref|label)\{[^}]*\}", "X", tex)
    tex = re.sub(r"\\[a-zA-Z]+\*?", " ", tex)
    return len(re.findall(r"[A-Za-z0-9]\S*", re.sub(r"[{}$~\\]", " ", tex)))


def docx_texto(nome: str) -> str:
    d = docx.Document(OUT / nome)
    partes = [p.text for p in d.paragraphs]
    partes += [c.text for t in d.tables for row in t.rows for c in row.cells]
    return normalise(" ".join(partes))


def numeros(txt: str) -> set[str]:
    return set(re.findall(r"\d[\d,]*\.?\d*", txt.replace("~", " ")))


def main() -> None:
    v = json.loads(cn.NUMBERS.read_text(encoding="utf-8"))
    tex = (OUT / "manuscript.tex").read_text(encoding="utf-8")
    prob: list[str] = []

    def ok(cond: bool, msg: str) -> None:
        print(f"  {'OK  ' if cond else 'ERRO'} {msg}")
        if not cond:
            prob.append(msg)

    resumo = tex.split("\\section*{Abstract}")[1].split("\\noindent\\textbf{Keywords:}")[0]
    chaves = re.search(r"Keywords:\} (.*)", tex).group(1).split(";")
    n_res = palavras(resumo)
    ok(n_res <= 250, f"abstract com {n_res} palavras (limite 250)")
    ok(1 <= len(chaves) <= 7, f"{len(chaves)} palavras-chave (1 a 7)")
    total = palavras(tex[tex.index("\\section*{Abstract}"):])
    ok(total <= 7000, f"{total} palavras com abstract, declaracoes e referencias (limite 7.000)")
    bullets = [b[2:] for b in (OUT / "highlights.md").read_text().splitlines() if b.startswith("- ")]
    ok(3 <= len(bullets) <= 5 and max(map(len, bullets)) <= 85,
       f"{len(bullets)} highlights, maior com {max(map(len, bullets))} caracteres (3 a 5, ate 85)")
    im = Image.open(OUT / "graphical_abstract.png")
    ok(im.width >= 1328 and im.width > im.height, f"graphical abstract {im.width}x{im.height} px")
    n_fig = tex.count("\\begin{figure}")
    ok(all((OUT / "figures" / f"Figure_{i}.pdf").exists() for i in range(1, n_fig + 1)),
       f"{n_fig} figuras em arquivo separado")

    # o corpo tem que ser o mesmo texto da versao PLOS, que os coautores aprovaram
    plos = bp.render(ba.corpo(), v, "submit")[0]
    acta = tex[tex.index("\\section{Introduction}"):tex.index("\\section*{Data availability}")]
    limpa = lambda s: re.sub(r"\s+", " ", s.replace("section*{", "section{").replace("Fig.~", "Fig~")).strip()
    ok(limpa(plos) == limpa(acta), "corpo identico ao da versao PLOS")

    for rotulo, formas, origem in cn.afirmacoes(v):
        if not any(f in tex for f in formas):
            ok(False, f"manuscrito sem {rotulo} ({origem})")
    for nome in ("manuscript.tex", "highlights.md", "cover_letter.md"):
        txt = (OUT / nome).read_text(encoding="utf-8")
        ruins = [k for k in cn.LITERAIS_PROIBIDOS if k in txt]
        ok(not ruins, f"{nome} sem valor antigo {ruins or ''}")
        ok(not re.search("[\u2013\u2014\u2018\u2019\u201c\u201d\u2026]", txt), f"{nome} sem pontuacao proibida")

    pdf = normalise(" ".join(p.get_text() for p in pymupdf.open(OUT / "manuscript.pdf")))
    doc = docx_texto("manuscript.docx")
    corpo_num = numeros(acta)
    for nome, txt in (("abstract", resumo), ("highlights", " ".join(bullets)),
                      ("carta", (OUT / "cover_letter.md").read_text().split("Sincerely")[0])):
        fora = {n.rstrip(".,") for n in numeros(txt)} - {n.rstrip(".,") for n in corpo_num}
        fora -= {"14.4"}  # carta: 14,434,584 casos da OMS em milhoes
        ok(not fora, f"numeros de {nome} presentes no corpo {fora or ''}")
    chave = {n.rstrip(".,") for n in numeros(acta) if len(re.sub(r"\D", "", n)) >= 3}
    falta = {n for n in chave if n in pdf and n not in doc}
    ok(not falta, f"{len(chave)} numeros do corpo tambem no docx {falta or ''}")
    ok("??" not in pdf, "sem referencia cruzada quebrada")
    d = docx.Document(OUT / "manuscript.docx")
    ok("lnNumType" in d.sections[0]._sectPr.xml and d.styles["Body Text"].paragraph_format.line_spacing == 2.0,
       "docx com linhas numeradas e espaco duplo")
    ok(len(d.tables) == tex.count("\\begin{table}"), f"{len(d.tables)} tabelas editaveis no docx")
    ok("Zero-shot foundation model versus" in doc.split("Abstract")[0], "titulo presente no docx")
    ok(all(f"Fig. {i}." in doc for i in range(1, n_fig + 1)), "legendas das figuras no docx")
    rot = re.findall(r"\\multicolumn\{\d+\}\{\w+\}\{(?:\\textit\{)?([^{}\\]+)\}", acta)
    junto = re.sub(r"\s+", "", doc)
    perdidos = [r for r in rot if re.sub(r"\s+", "", r) not in junto]
    ok(len(rot) > 0 and not perdidos, f"{len(rot)} subtitulos de tabela no docx {perdidos or ''}")
    pend = doc.count("[PENDING")
    if pend:
        print(f"  AVISO {pend} pendencia(s) no texto: resolver antes de submeter")
    print(f"\nPROBLEMAS: {len(prob)}")
    sys.exit(1 if prob else 0)


if __name__ == "__main__":
    main()
