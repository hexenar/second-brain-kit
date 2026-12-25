"""Pruebas del candado (settings.json), del lenguaje de diseño (DESIGN.md) y de las vistas HTML."""
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT / "scripts"))
from lint import color_largo, contraste  # noqa: E402

HOY = "2026-09-18"
CASOS = {
    "es": {"plantilla": "plantilla", "ejemplo": "vault_ejemplo", "vistas": "vistas", "avisos": "avisos",
           "tipo": "tipo", "archivo": "archivo", "red": "vista_con_red", "color": "vista_color_suelto",
           "contraste": "contraste_bajo", "suave": "tinta-suave", "comandos": ("mostrar.md", "estilo.md")},
    "en": {"plantilla": "plantilla-en", "ejemplo": "vault_example_en", "vistas": "views", "avisos": "warnings",
           "tipo": "type", "archivo": "file", "red": "view_uses_network", "color": "view_stray_color",
           "contraste": "low_contrast", "suave": "ink-soft", "comandos": ("show.md", "style.md")},
}


def correr(*args):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)


@pytest.fixture(params=["es", "en"])
def caso(request, tmp_path):
    destino = tmp_path / "v"
    assert correr(KIT / "init_vault.py", destino, "--lang", request.param).returncode == 0
    return destino, CASOS[request.param]


def avisos(vault, c):
    """[(tipo, archivo)] de los avisos; una vista o DESIGN.md nunca ponen el lint en rojo."""
    r = correr(vault / "scripts/lint.py", vault, "--json", "--hoy", HOY)
    assert r.returncode == 0, r.stdout + r.stderr
    return [(a[c["tipo"]], a[c["archivo"]]) for a in json.loads(r.stdout)[c["avisos"]]]


def vista(vault, c, html, nombre="2026-09-18-x.html"):
    ruta = vault / c["vistas"] / nombre
    ruta.write_text(html, encoding="utf-8")
    return f"{c['vistas']}/{nombre}"


# --- Candado ------------------------------------------------------------------------------

def test_vault_nuevo_trae_el_candado_y_los_comandos(caso):
    vault, c = caso
    negado = json.loads((vault / ".claude/settings.json").read_text(encoding="utf-8"))["permissions"]["deny"]
    assert negado == ["Edit(/raw/**)", "Edit(/wiki/log.md)"]
    for comando in c["comandos"]:
        assert (vault / ".claude/commands" / comando).is_file()
    assert (vault / "DESIGN.md").is_file()
    assert avisos(vault, c) == []


def test_force_conserva_permisos_y_diseno_del_usuario(caso):
    vault, c = caso
    idioma = "en" if c["vistas"] == "views" else "es"
    for rel in (".claude/settings.json", "DESIGN.md"):
        (vault / rel).write_text("mío\n", encoding="utf-8")
    assert correr(KIT / "init_vault.py", vault, "--lang", idioma, "--force").returncode == 0
    for rel in (".claude/settings.json", "DESIGN.md"):
        assert (vault / rel).read_text(encoding="utf-8") == "mío\n"


# --- Contraste ------------------------------------------------------------------------------

def test_contraste_wcag():
    assert contraste("#000", "#FFFFFF") == pytest.approx(21)
    assert contraste("#777777", "#FFFFFF") == pytest.approx(4.48, abs=0.01)
    assert color_largo("#AbC") == color_largo("#aabbccff") == "#aabbcc"


def test_contraste_bajo_en_claro_y_en_oscuro(caso):
    vault, c = caso
    diseno = vault / "DESIGN.md"
    original = diseno.read_text(encoding="utf-8")
    claro, oscuro = re.findall(rf"--{c['suave']}: (#\w+);", original)
    for viejo, malo in ((claro, "#BBBBBB"), (oscuro, "#444444")):
        diseno.write_text(original.replace(viejo, malo), encoding="utf-8")
        # Falla sobre el fondo y sobre la superficie.
        assert avisos(vault, c) == [(c["contraste"], "DESIGN.md")] * 2


# --- Vistas ---------------------------------------------------------------------------------

@pytest.mark.parametrize("html, malo", [
    ('<img src="https://x.org/a.png">', True),
    ("<script src=//x.org/a.js></script>", True),
    ('<link rel="stylesheet" href="https://x.org/a.css">', True),
    ('<style>@import "https://x.org/a.css";</style>', True),
    ("<style>body{background:url(https://x.org/a.png)}</style>", True),
    ('<a href="https://x.org/">fuente</a>', False),
    ('<img src="data:image/png;base64,AAAA">', False),
])
def test_vista_con_red(caso, html, malo):
    vault, c = caso
    rel = vista(vault, c, html)
    assert avisos(vault, c) == ([(c["red"], rel)] if malo else [])


@pytest.mark.parametrize("html, malo", [
    ("<style>p{color:#123456}</style>", True),
    ('<p style="color:#f0f">x</p>', True),
    ('<svg><rect fill="#ABCDEF"/></svg>', True),
    ("<style>p{color:#1c1f23;background:#fff}</style>", False),
    ('<a href="#abc">ir</a> &#123; caso #456', False),
    ("<style>#cafe-menu{margin:0}</style>", False),
])
def test_vista_color_suelto(caso, html, malo):
    vault, c = caso
    rel = vista(vault, c, html)
    assert avisos(vault, c) == ([(c["color"], rel)] if malo else [])


def test_sin_design_md_no_se_juzgan_colores(caso):
    """Una wiki anterior a la v1.2.0 no se llena de avisos."""
    vault, c = caso
    (vault / "DESIGN.md").unlink()
    vista(vault, c, "<style>p{color:#123456}</style>")
    assert avisos(vault, c) == []


# --- Vaults de ejemplo ----------------------------------------------------------------------

@pytest.mark.parametrize("idioma", ["es", "en"])
def test_ejemplo_al_dia_con_la_plantilla(idioma):
    c = CASOS[idioma]
    plantilla, ejemplo = KIT / c["plantilla"], KIT / "tests" / c["ejemplo"]
    rutas = [Path("DESIGN.md"), Path(".claude/settings.json"),
             *(r.relative_to(plantilla) for r in (plantilla / ".claude/commands").glob("*.md"))]
    for rel in rutas:
        assert (ejemplo / rel).read_bytes() == (plantilla / rel).read_bytes(), rel
    # CLAUDE.md solo cambia en el título.
    cuerpos = [(d / "CLAUDE.md").read_text(encoding="utf-8").split("\n", 1)[1] for d in (plantilla, ejemplo)]
    assert cuerpos[0] == cuerpos[1]


@pytest.mark.parametrize("idioma", ["es", "en"])
def test_ejemplo_trae_una_vista_con_el_bloque_de_design_md(idioma):
    c = CASOS[idioma]
    ejemplo = KIT / "tests" / c["ejemplo"]
    vistas = list((ejemplo / c["vistas"]).glob("*.html"))
    assert len(vistas) == 1
    bloque = re.search(r"```css\n(.*?)\n```", (ejemplo / "DESIGN.md").read_text(encoding="utf-8"), re.S).group(1)
    assert bloque in vistas[0].read_text(encoding="utf-8")
    assert avisos(ejemplo, c) == []


@pytest.mark.parametrize("readme, idioma", [("README.md", "es"), ("README.en.md", "en")])
def test_readme_explica_todos_los_tipos_del_lint(readme, idioma):
    from lint import IDS_EN
    texto = (KIT / readme).read_text(encoding="utf-8")
    faltan = [t for t in (IDS_EN if idioma == "es" else IDS_EN.values()) if f"`{t}` |" not in texto]
    assert faltan == []
