"""Genera figma/plugin/code.js inserendo nel plugin i file SVG del design system.
Uso, dalla cartella del progetto:  python3 figma/sorgente/genera.py
"""
import base64, json, re, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
pulisci = lambda s: re.sub(r"<title>.*?</title>", "", s.strip())
assets = {
    "tessere": {p.stem: pulisci(p.read_text()) for p in sorted((R / "design-system/tessere").glob("*.svg"))},
    "marchio": {p.stem.replace("marchio-", ""): pulisci(p.read_text()) for p in sorted((R / "design-system/marchio").glob("marchio-*.svg"))},
    "albero": pulisci((R / "design-system/illustrazioni/albero.svg").read_text()),
    "stella": pulisci((R / "design-system/marchio/stella.svg").read_text()),
    # Loghi PNG di chi organizza le attività, in base64 (figma.createImage).
    "loghi": {"orchestra-fiati-livenza": base64.b64encode((R / "assets/giorno-12/orchestra-fiati-livenza.png").read_bytes()).decode()},
    "giorni": json.loads((R / "figma/sorgente/giorni.json").read_text()),
    "botteghe": json.loads((R / "figma/sorgente/botteghe.json").read_text()),
    "illustrazioni": {n: pulisci((R / f"design-system/illustrazioni/{n}.svg").read_text()) for n in ["pattino", "panettone", "corridore-verde", "corridore-rosso", "giostra"]},
}
tpl = (R / "figma/sorgente/code.template.js").read_text()
(R / "figma/plugin/code.js").write_text(tpl.replace("__ASSETS__", json.dumps(assets, ensure_ascii=False)))
(R / "pagine/giorni-dati.js").write_text("// Generato da figma/sorgente/genera.py da figma/sorgente/giorni.json: non modificare a mano.\nconst GIORNI = " + json.dumps(assets["giorni"], ensure_ascii=False) + ";\n")
(R / "pagine/botteghe-dati.js").write_text("// Generato da figma/sorgente/genera.py da figma/sorgente/botteghe.json: non modificare a mano.\nconst BOTTEGHE = " + json.dumps(assets["botteghe"], ensure_ascii=False) + ";\n")
print("code.js:", len(assets["tessere"]), "tessere,", len(assets["marchio"]), "marchi,", len(assets["illustrazioni"]), "illustrazioni")
