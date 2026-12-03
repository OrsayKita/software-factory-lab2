from pathlib import Path

from rechner import addiere, durchschnitt

ergebnisse = [
    ("2 + 3", addiere(2, 3)),
    ("Durchschnitt von 2, 4, 6", durchschnitt([2, 4, 6])),
]

zeilen = "\n".join(f"<li>{name} = {wert}</li>" for name, wert in ergebnisse)

html = f"""<!DOCTYPE html>
<html lang="de">
<head><meta charset="utf-8"><title>Software Factory</title></head>
<body>
<h1>Meine erste Software Factory</h1>
<ul>
{zeilen}
</ul>
<p>Automatisch gebaut und veröffentlicht von meiner Pipeline.</p>
</body>
</html>
"""

Path("site").mkdir(exist_ok=True)
Path("site/status.html").write_text(html, encoding="utf-8")
print("Webseite erstellt: site/status.html")
