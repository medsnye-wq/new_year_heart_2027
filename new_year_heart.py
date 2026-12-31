"""ألعاب نارية + قلب. لا يحتاج أي مكتبة خارجية.
التشغيل: python new_year_heart.py  (يفتح المتصفح)
"""
import os
import pathlib
import subprocess
import webbrowser

VERSE = ["عَسَى رَبُّنَا أَنْ يُبْدِلَنَا خَيْرًا مِنْهَا", "إِنَّا إِلَى رَبِّنَا رَاغِبُونَ"]
HEART_TEXT = "عامًا مليئًا بالتميز"

PAGE = r"""<!DOCTYPE html>
<meta charset="utf-8">
<title>2027</title>
<style>
body{margin:0;background:#04060f;display:flex;justify-content:center;align-items:center;height:100vh}
canvas{height:100vh;max-width:100vw;object-fit:contain}
</style>
<canvas width="720" height="960"></canvas>
<script>
const c = document.querySelector("canvas"), g = c.getContext("2d");
const VERSE = "__VERSE__".split("|"), HEART_TEXT = "__HEART__";
const COLORS = ["#ff5a6e","#ffcd3c","#46e6d2","#6eb4ff","#be6eff","#ff6ec8","#5af082"];
const TAU = Math.PI * 2;
let seed = 7, frame = 0;
const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;

function text(s, x, y, color, size, alpha = 1) {
  g.globalAlpha = Math.max(0, Math.min(1, alpha));
  g.fillStyle = color;
  g.font = "bold " + size + "px Arial";
  g.textAlign = "center";
  g.textBaseline = "middle";
  g.fillText(s, x, y);
  g.globalAlpha = 1;
}

/* انفجار من رموز صغيرة */
function burst(x, y, radius, color, age, count, key) {
  if (age < 0 || age > 2.6) return;
  const spread = 1 - Math.exp(-3 * age), fade = Math.min(1, (2.6 - age) / 1.4);
  let s = key * 997 + 13;
  const r = () => (s = s * 16807 % 2147483647) / 2147483647;
  for (let i = 0; i < count; i++) {
    const a = r() * TAU, d = radius * Math.pow(r(), 0.4) * spread;
    text("*+xo01"[i % 6], x + d * Math.cos(a), y + d * Math.sin(a) + 7 * age * age,
         color, 13, fade * (0.5 + 0.5 * rnd()));
  }
}

/* المدينة والجسر والماء */
const city = Array.from({length: 260}, () => [rnd() * 720, 790 - rnd() * 90]);
function scenery(t) {
  g.fillStyle = "#e0b860";
  city.forEach(p => g.fillRect(p[0], p[1], 2, 3));
  for (let x = 0; x <= 720; x += 6) {
    const u = (x - 360) / 235;
    const y = Math.abs(u) <= 1 ? 765 - 95 * u * u : 670 + (Math.abs(x - 360) - 235) * 0.75;
    g.fillStyle = "#6e91be";
    g.fillRect(x, y, 2, 2);
  }
  [125, 595].forEach(x => {
    g.fillStyle = "#4678b4";
    g.fillRect(x - 9, 670, 3, 120);
    g.fillRect(x + 7, 670, 3, 120);
    for (let y = 680; y < 790; y += 25) g.fillRect(x - 8, y, 16, 2);
  });
  g.fillRect(0, 790, 720, 2);
  for (let y = 800; y < 960; y += 8)
    for (let x = 0; x < 720; x += 24)
      text("~~", x + 12 * Math.sin(t * 2 + y), y, COLORS[(x + y) / 8 % 7 | 0], 14, 0.3);
}

/* القلب */
const heart = [];
for (const s of [14, 15.2, 16.4, 17.6, 19])
  for (let i = 0; i < 110; i++) {
    const a = TAU * i / 110;
    heart.push([16 * Math.sin(a) ** 3 * s,
      -(13 * Math.cos(a) - 5 * Math.cos(2*a) - 2 * Math.cos(3*a) - Math.cos(4*a)) * s]);
  }
for (let i = heart.length - 1; i > 0; i--) {
  const j = Math.floor(rnd() * (i + 1));
  [heart[i], heart[j]] = [heart[j], heart[i]];
}

/* وداع 2026: أرقام فضية تتحول إلى غبار يتساقط */
const off = document.createElement("canvas");
off.width = 720; off.height = 960;
const o = off.getContext("2d");
o.font = "bold 210px Arial"; o.textAlign = "center"; o.textBaseline = "middle";
o.fillText("2026", 360, 300);
const pixels = o.getImageData(0, 0, 720, 960).data, dust = [];
for (let y = 200; y < 400; y += 6)
  for (let x = 100; x < 620; x += 6)
    if (pixels[(y * 720 + x) * 4 + 3] > 128) dust.push([x, y, rnd(), rnd()]);

function farewell(t) {
  g.fillStyle = "#dfe8ff";           /* هلال */
  g.beginPath(); g.arc(610, 100, 38, 0, TAU); g.fill();
  g.fillStyle = "#04060f";
  g.beginPath(); g.arc(594, 90, 34, 0, TAU); g.fill();
  for (let i = 0; i < 70; i++)       /* أوراق ضوء تتساقط بهدوء */
    text("*", (i * 137) % 720 + 18 * Math.sin(t + i), (i * 89 + t * (25 + i % 20)) % 780,
         "#9fb4e0", 12 + i % 8, 0.5);
  if (t < 5.2) {
    g.shadowBlur = 25; g.shadowColor = "#8fb0ff";
    text("2026", 360, 300, "#cfdcff", 210, t / 1.2);
    g.shadowBlur = 0;
  } else {
    dust.forEach(([x, y, a, b]) => {
      const k = Math.max(0, t - 5.2 - (x - 100) / 900);
      text("*", x + (a - 0.5) * 90 * k, y + (60 + 160 * b) * k * k, "#cfdcff", 11, 1 - k / 1.8);
    });
  }
  const v = Math.min((t - 1.2) / 1, 7.4 - t);
  if (v > 0)
    VERSE.forEach((line, i) => text(line, 360, 480 + i * 70, "#ffffff", 40, v));
}

function draw() {
  const t = frame / 30;
  g.fillStyle = "#04060f";
  g.fillRect(0, 0, 720, 960);
  scenery(t);
  if (t < 7.5) { farewell(t); frame++; return; }

  /* استقبال 2027: صاروخ وألعاب نارية */
  const u = t - 7.5;
  if (u < 1.2) {
    const y = 790 - 460 * (1 - (1 - u / 1.2) ** 2);
    for (let i = 0; i < 15; i++) text("|", 360, y + i * 10, "#ffc85a", 16, 1 - i / 15);
  }
  burst(360, 330, 270, "#fff5e1", u - 1.2, 900, 1);
  COLORS.forEach((col, i) => burst(360 + 95 * Math.cos(i * TAU / 7),
    330 + 95 * Math.sin(i * TAU / 7), 70, col, u - 1.7 - i * 0.16, 170, i + 2));
  if (u > 4 && u < 8.5) {
    const a = Math.min((u - 4) / 0.8, (8.5 - u) / 0.8);
    g.shadowBlur = 20; g.shadowColor = "#ffc85a";
    text("2027", 360, 300, "#ffd36b", 210, a);
    text("HAPPY NEW YEAR", 360, 480, "#fff5e1", 62, a);
    g.shadowBlur = 0;
  }
  for (let n = Math.max(0, Math.floor((u - 5) / 0.9) - 3); u > 5 && n <= (u - 5) / 0.9; n++)
    burst(90 + (n * 233) % 540, 95 + (n * 71) % 90, 65, COLORS[n % 7], u - 5 - n * 0.9, 130, n + 20);

  /* القلب */
  if (u > 8.5) {
    const beat = u > 11.5 ? 1 + 0.035 * Math.max(0, Math.sin(t * 6.6)) ** 3 : 1;
    const shown = Math.min(heart.length, (frame - 480) * 8);
    for (let i = 0; i < shown; i++)
      text("I love you", 360 + heart[i][0] * beat, 400 + heart[i][1] * beat, "#f2586e", 12);
    if (u > 11) text(HEART_TEXT, 360, 410, "#ffd36b", 36, u - 11);
  }
  frame++;
}

if (!window.manual) {
  let last = 0;
  (function loop(now) {
    if (now - last >= 32) { draw(); last = now; }
    requestAnimationFrame(loop);
  })(0);
  c.onclick = () => frame = 0;   /* انقر للإعادة */
}
</script>
"""

page = PAGE.replace("__VERSE__", "|".join(VERSE)).replace("__HEART__", HEART_TEXT)
path = pathlib.Path(__file__).with_name("new_year_heart.html").resolve()
path.write_text(page, encoding="utf-8")
# يفتح في Edge مباشرة حتى لا يُفتح في المفكرة
edge = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
if os.path.exists(edge):
    subprocess.Popen([edge, path.as_uri()])
else:
    webbrowser.open(path.as_uri())
print("تم:", path.name)