"""Aplica los «juegos» por toma: primeros planos, detalles e interacción (notas del 2026-12-09)."""
import pathlib
P = pathlib.Path(__file__).parent
def rep(f, pares):
    p = P / f; s = p.read_text(encoding="utf-8")
    for a, b in pares:
        assert a in s, f"no encuentro en {f}: {a[:70]}"
        s = s.replace(a, b, 1)
    p.write_text(s, encoding="utf-8")

MAMA = "{ ropa: '#E86A92', ropaO: '#C24F75', piel: '#C98E62', pielO: '#A8714A', pelo: '#2A1A12', pant: '#3A2E5A' }"
rep("escenas2.js.txt", [
    # título dentro del cuadro
    ('font-size="190" filter="url(#duro)" style="fill:url(#tOro)', 'font-size="150" filter="url(#duro)" style="fill:url(#tOro)'),
    # S1: mamá al fondo que se asusta (sin planta)
    ("<g id=\"pjM1\"></g></g>`);\n  viste('cam1', { ventana: true, vx: 560, lampara: false, planta: true, px: 980,",
     "<g id=\"pjMa1\"></g><g id=\"pjM1\"></g></g>`);\n  viste('cam1', { ventana: true, vx: 560, lampara: false, planta: false, px: 980,"),
    ("peinado(m1.firstElementChild, 'rizos', PJ.mateo.pelo);",
     f"peinado(m1.firstElementChild, 'rizos', PJ.mateo.pelo);\n  const ma1 = persona($('pjMa1'), {MAMA}, 930, 1530, 0.74, ['mono', '#2A1A12']);"),
    # S2: mamá en la puerta, la puerta se cierra sobre ella
    ('<g transform="translate(800 0)"><rect x="0" y="760" width="250" height="740" fill="#2A2048"/>',
     '<g transform="translate(800 0)"><rect x="0" y="760" width="250" height="740" fill="#5A4E7A"/><g id="pjMa2"></g>'),
    ("const c2 = persona(", f"const ma2 = persona($('pjMa2'), {MAMA}, 125, 1500, 0.62, ['mono', '#2A1A12']);\n  const c2 = persona("),
    # S3: partículas de polvo que caen sobre las cosas
    ('<g id="pjD3"></g></g>`);', '<g id="cae3">${Array.from({ length: 22 }, (_, i) => `<circle class="pc3" data-i="${i}" r="${3 + (i % 3) * 2}" fill="#fff" opacity="0"/>`).join(\'\')}</g><g id="pjD3"></g></g>`);'),
    # S4: moscas de la cartera vacía + mamá detrás del mueble
    ('<g id="mon4">', '<g id="mos4">${Array.from({ length: 4 }, (_, i) => `<g class="ms" data-i="${i}" style="opacity:0"><ellipse rx="10" ry="8" fill="#1E1830"/><ellipse class="al" cx="-6" cy="-9" rx="10" ry="6" fill="#DDEBFF" opacity=".85"/><ellipse class="al" cx="6" cy="-9" rx="10" ry="6" fill="#DDEBFF" opacity=".85"/></g>`).join(\'\')}</g><g id="mon4">'),
    ("<g filter=\"url(#sombra)\" transform=\"translate(760 1170)\"><rect x=\"-200\" y=\"0\" width=\"400\" height=\"330\" rx=\"14\" fill=\"#A86B3E\"/>",
     "<g id=\"pjMa4\"></g><g filter=\"url(#sombra)\" transform=\"translate(760 1170)\"><rect x=\"-200\" y=\"0\" width=\"400\" height=\"330\" rx=\"14\" fill=\"#A86B3E\"/>"),
    ("const v4 = persona(", f"const ma4 = persona($('pjMa4'), {MAMA}, 860, 1560, 0.72, ['mono', '#2A1A12']);\n  const v4 = persona("),
    # S5: «¡YO PUEDO!» → se va a la esquina, se encoge y todo se oscurece
    ('<text y="-12" text-anchor="middle" class="tx" font-size="56" fill="#1E1830">«YO LO DEJO</text><text y="60" text-anchor="middle" class="tx" font-size="56" fill="#6A6BAA">CUANDO QUIERA»</text>',
     '<text y="-6" text-anchor="middle" class="tx" font-size="78" fill="#1E1830">¡YO PUEDO</text><text y="66" text-anchor="middle" class="tx" font-size="58" fill="#6A6BAA">DEJARLO!</text>'),
    ('<g id="pjA5"></g>', '<rect id="osc5" x="-300" y="-300" width="1680" height="2520" fill="#0B0820" opacity="0"/><circle id="foco5" cx="900" cy="1300" r="260" fill="#9FA0E0" opacity="0" filter="url(#bl20)"/><g id="pjA5"></g>'),
    ("`<ellipse class=\"es5\" cx=\"${480 + i * 52}\" cy=\"${1490 - i * 10}\"", "`<ellipse class=\"es5\" cx=\"${1010 - i * 16}\" cy=\"${1380 + i * 22}\""),
    ('<circle cx="920" cy="1400" r="26" stroke="#3E4250" stroke-width="16"/></g>', '<circle cx="1030" cy="1360" r="26" stroke="#3E4250" stroke-width="16"/></g>'),
    ("viste('cam5', { ventana: true, vx: 80, lampara: true, lx: 940,", "viste('cam5', { ventana: true, vx: 80, lampara: false, lx: 940,"),
])

rep("runtime.js.txt", [
    # S1: primer plano de la cara (preocupado → asustado → molesto), luego se abre, golpe y la mamá se asusta
    ("camS($('cam1'), t, [[ES[1][1], 560, 1060, 1.0], [A.irr - 0.4, 600, 880, 1.45, 1.2]]);",
     "camS($('cam1'), t, [[ES[1][1], 620, 860, 2.3], [A.irr - 0.55, 560, 1080, 1.0, 0.8]]);\n      { const m = ma1.firstElementChild; respira(m, t, 13); expr(m, t > A.irr ? 'asustado' : 'preocupado', t, 13); gesV(m, t > A.irr ? ['sorpresa', 'cabeza'] : ['juntas', 'pecho'], t, 13, 1.4); }"),
    ("expr(g, 'enojado', t, 3);", "expr(g, t < A.uno + 0.7 ? 'preocupado' : t < A.uno + 1.5 ? 'asustado' : 'enojado', t, 3);"),
    # S2: empieza en la mamá en la puerta → la chica → candado → primer plano triste
    ("camS($('cam2'), t, [[ES[2][1], 520, 1040, 1.0], [A.encierra - 0.3, 760, 1000, 1.25, 1.0], [A.fuera - 0.2, 420, 920, 1.4, 1.0]]);",
     "camS($('cam2'), t, [[ES[2][1], 900, 1150, 1.6], [A.dos + 0.6, 560, 1040, 1.0, 0.9], [A.encierra - 0.2, 920, 1120, 1.4, 0.8], [A.fuera - 0.3, 330, 800, 2.1, 0.9]]);\n      { const m = ma2.firstElementChild; respira(m, t, 14); expr(m, 'preocupado', t, 14); gesV(m, ['señala', 'hablar', 'pecho'], t, 14, 1.0); }"),
    # S3: detalle de las cosas empolvándose → su cara → plano abierto
    ("camS($('cam3'), t, [[ES[3][1], 540, 1060, 1.0], [A.trabajo - 0.3, 760, 1100, 1.4, 1.1], [A.disfr - 0.2, 300, 960, 1.45, 1.0]]);",
     "camS($('cam3'), t, [[ES[3][1], 780, 1110, 2.3], [A.trabajo + 0.1, 230, 800, 2.1, 1.0], [A.disfr + 0.1, 540, 1060, 1.0, 1.0]]);\n      document.querySelectorAll('#cae3 .pc3').forEach((c) => { const i = +c.dataset.i, u = ((t - ES[3][1]) * 0.35 + i * 0.137) % 1; c.setAttribute('cx', (500 + (i * 97) % 540 + 14 * Math.sin(t * 2 + i)).toFixed(0)); c.setAttribute('cy', (880 + 320 * u).toFixed(0)); c.setAttribute('opacity', (t > ES[3][1] ? 0.7 * Math.sin(u * Math.PI) : 0).toFixed(2)); });"),
    # S4: detalle de la cartera (la sacude, salen moscas) → su cara → cajón y mamá
    ("camS($('cam4'), t, [[ES[4][1], 540, 1080, 1.0], [A.dinero - 0.3, 560, 1060, 1.25, 1.0], [A.faltan - 0.1, 640, 1180, 1.3, 1.0]]);",
     "camS($('cam4'), t, [[ES[4][1], 760, 1010, 2.5], [A.dinero + 0.2, 300, 830, 2.0, 0.9], [A.faltan - 0.3, 640, 1150, 1.15, 0.9]]);\n      { const sk = t < A.dinero + 0.2 ? Math.sin(t * 22) * 9 : 0; $('bil4').setAttribute('transform', `translate(760 ${(1030 + Math.abs(sk)).toFixed(1)}) rotate(${sk.toFixed(1)})`);\n        document.querySelectorAll('#mos4 .ms').forEach((f) => { const i = +f.dataset.i, a = ES[4][1] + 0.5 + i * 0.25, u = X.seg(t, a, a + 2.6), ang = t * 5 + i * 1.6;\n          f.style.opacity = (u > 0 && u < 1 ? 1 : 0).toFixed(2); f.setAttribute('transform', `translate(${(760 + 110 * u * Math.cos(ang)).toFixed(0)} ${(1000 - 260 * u + 50 * Math.sin(ang * 1.3)).toFixed(0)})`);\n          f.querySelectorAll('.al').forEach((w) => w.setAttribute('ry', (6 * Math.abs(Math.sin(t * 60 + i))).toFixed(1))); });\n        const m = ma4.firstElementChild; respira(m, t, 15); expr(m, t > A.faltan ? 'asustado' : 'neutral', t, 15); gesV(m, t > A.faltan ? ['cabeza', 'sorpresa'] : ['reposo', 'juntas'], t, 15, 1.3); }"),
    # S5: ¡yo puedo! (puño arriba) → se va a la esquina, se encoge, oscuridad, cadena
    ("camS($('cam5'), t, [[ES[5][1], 520, 1040, 1.0], [A.dejar - 0.2, 620, 960, 1.05, 1.0], [A.nopuede - 0.2, 620, 1240, 1.15, 1.0]]);",
     "camS($('cam5'), t, [[ES[5][1], 540, 1060, 1.0], [A.dejar - 0.3, 560, 900, 1.25, 0.8], [A.nopuede + 0.2, 880, 1250, 1.5, 1.2]]);\n      { const w = X.C.inOut(X.seg(t, A.nopuede - 0.1, A.nopuede + 0.9)), cr = X.C.inOut(X.seg(t, A.nopuede + 0.8, A.nopuede + 1.4));\n        $('pjA5').setAttribute('transform', `translate(${(460 * w).toFixed(1)} 0) translate(440 1560) scale(1 ${(1 - 0.3 * cr).toFixed(3)}) translate(-440 -1560)`);\n        $('osc5').setAttribute('opacity', (0.62 * X.C.inOut(X.seg(t, A.nopuede + 0.3, A.nopuede + 1.5))).toFixed(2)); $('foco5').setAttribute('opacity', (0.35 * cr).toFixed(2)); }"),
    ("if (np) ges(g, 'pecho', t, 7, X.C.blando(X.seg(t, A.nopuede, A.nopuede + 0.4)), 'hablar'); else gesV(g, ['hablar', 'señala', 'izq', 'manos'], t, 7, 1.3);",
     "if (np) ges(g, 'cruzados', t, 7, X.C.blando(X.seg(t, A.nopuede + 0.6, A.nopuede + 1.2)), 'celebra'); else if (t > A.dejar - 0.4) ges(g, 'celebra', t, 7, X.C.blando(X.seg(t, A.dejar - 0.4, A.dejar)), 'hablar'); else gesV(g, ['hablar', 'señala', 'izq'], t, 7, 1.2);"),
    ("X.anima($('bur5'), t, { entra: A.dejar - 0.3,", "X.anima($('bur5'), t, { entra: A.dejar - 0.4,"),
])
print("ok")
