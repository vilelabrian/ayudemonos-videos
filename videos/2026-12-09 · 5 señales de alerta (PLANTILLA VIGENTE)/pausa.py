"""Inserta una pausa de 1,2 s en la voz justo después de «pero no puede.» y corre el timeline."""
import json, pathlib, subprocess
P = pathlib.Path(__file__).parent; V = P / "voz"; PAUSA = 1.2
js = (V / "timeline.js").read_text(encoding="utf-8")
tl = json.loads(js[js.index("{"):js.rindex("}") + 1])
w = tl["palabras"]; i = max(k for k, p in enumerate(w) if p["w"].lower().startswith("puede") and k > 0 and w[k - 1]["w"].lower() == "no")
corte = round((w[i]["e"] + w[i + 1]["s"]) / 2, 3)
for p in w[i + 1:]: p["s"] = round(p["s"] + PAUSA, 3); p["e"] = round(p["e"] + PAUSA, 3)
tl["dur"] = round(tl["dur"] + PAUSA, 2)
(V / "timeline.js").write_text("window.TIMELINE = " + json.dumps(tl, ensure_ascii=False) + ";\n", encoding="utf-8")
src = V / "voz-solo.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-filter_complex",
    f"[0]atrim=0:{corte},asetpts=N/SR/TB[a];[0]atrim={corte},asetpts=N/SR/TB[b];[a]apad=pad_dur={PAUSA}[a2];[a2][b]concat=n=2:v=0:a=1,apad=pad_dur=3.8",
    str(V / "voz.wav")], check=True)
print("pausa en", corte, "s · nueva duración", tl["dur"])
