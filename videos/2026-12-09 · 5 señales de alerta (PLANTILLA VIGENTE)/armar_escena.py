"""Arma escena.html: motor y personajes de la plantilla vigente («El celular es una droga») + escenas nuevas."""
import pathlib, re
P = pathlib.Path(__file__).parent
B = (P / "escena-base.html").read_text(encoding="utf-8").split("\n")
L = lambda a, b: B[a - 1:b]          # líneas a..b (1-indexadas, inclusive)
rd = lambda f: (P / f).read_text(encoding="utf-8").rstrip("\n").split("\n")

cab = L(1, 80); cab[1] = cab[1].replace("El celular es una droga", "5 señales de alerta de una adicción")
cta = """  cinta('cbu', 'BUSCA AYUDA PROFESIONAL', '', '#26AEA0', 300);
  fem(pS9.firstElementChild, 'suelto', '#5A3320', '#C2455A');
  hud.insertAdjacentHTML('beforeend', `<g transform="translate(540 1420)"><g class="fl"><g id="cta" style="opacity:0" filter="url(#sombra)"><rect x="-480" y="-150" width="960" height="300" rx="40" fill="#fff" stroke="#1E1830" stroke-width="7"/>${brillo(-480, -150, 960, 300, 40)}
    <rect x="-480" y="-150" width="960" height="80" rx="40" fill="#6A6BAA"/><rect x="-480" y="-100" width="960" height="30" fill="#6A6BAA"/>
    <text y="-96" text-anchor="middle" class="tx" font-size="36" fill="#fff" style="letter-spacing:3px">PLANES DE REHABILITACIÓN</text>
    <g id="ctaN"><text y="44" text-anchor="middle" font-size="120" filter="url(#duro)" style="fill:url(#tVerde);font-family:'Inter Display';font-weight:900" stroke="#1E1830" stroke-width="8" paint-order="stroke">933 902 269</text></g>
    <text y="116" text-anchor="middle" class="ficha" font-size="32" fill="#6B6585">Escríbenos o llámanos</text></g></g></g>`);"""
subs = L(414, 428)
subs = [re.sub(r"const CL = new Set\(\[.*?\]\);", "const CL = new Set(['adicción','irritabilidad.','encierra','abandona','dinero','dejarlo…','nada.','profesional.','ayudémonos.','rehabilitación.']);", s) for s in subs]
esc2 = "\n".join(rd("escenas2.js.txt"))
esc2 = re.sub(r"  const fem = .*?return q; \};", lambda m: "\n".join(rd("fem.js.txt")), esc2, count=1, flags=re.S)
helpers = [s.replace("+ (n === 'triste' ? 6 : 0)).toFixed(2)})`); };", "+ (n === 'triste' ? 6 : 0)).toFixed(2)})${g.dataset.fem ? ' scale(.86)' : ''}`); };") for s in L(102, 226)]
assert any("dataset.fem" in s for s in helpers), "no se pudo escalar la cabeza femenina"
cierre = [s.replace("[[110, 1140, 1], [970, 1140, 1.05]]", "[[-40, 1140, 1], [1120, 1140, 1.05]]") for s in L(351, 385)]  # arboles fuera del logo
out = cab + rd("escenas.js.txt") + helpers + esc2.split("\n") + cierre + [cta] + L(394, 396) + subs + rd("runtime.js.txt")
_unused = cab +rd("escenas.js.txt") + L(102, 226) + rd("escenas2.js.txt") + L(351, 385) + [cta] + L(394, 396) + subs + rd("runtime.js.txt")
(P / "escena.html").write_text("\n".join(out) + "\n", encoding="utf-8")
print("ok", len(out), "líneas")
