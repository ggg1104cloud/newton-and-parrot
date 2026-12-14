# -*- coding: utf-8 -*-
"""把竖版舞台从固定 1080x1546 改成按屏比例自适应：内容放大到接近满宽，
多出来的高度分配给天空 / 滑杆与答题卡间隙 / 底部留白。"""
import io, re, sys

p = 'index.html'
s = io.open(p, encoding='utf8').read()
orig = s

def rep(old, new, cnt=1, tag=''):
    global s
    assert old in s, 'MISS %s: %s' % (tag, old[:90])
    s = s.replace(old, new, cnt)

# ============ 1) CSS：所有几何量改成 var(--k) / var(--ox) / var(--oy) / var(--gap) ============
rep("""#stage{
  position:absolute;left:0;top:0;width:1080px;height:1546px;transform-origin:0 0;
  background:#fff;overflow:hidden;
}""",
"""#stage{
  position:absolute;left:0;top:0;width:1080px;height:1546px;transform-origin:0 0;
  background:#fff;overflow:hidden;
  /* 由 layout() 写入：内容缩放系数与设计稿原点偏移 */
  --k:1; --ox:0px; --oy:0px; --gap:0px;
}""", tag='stage')

rep("#tree{position:absolute;left:110px;top:-58px;width:720px;height:569px;z-index:3;pointer-events:none;}",
    "#tree{position:absolute;left:calc(var(--ox) + 110px*var(--k));top:calc(var(--oy) - 58px*var(--k));\n"
    "  width:calc(720px*var(--k));height:calc(569px*var(--k));z-index:3;pointer-events:none;}", tag='tree')

rep("""  position:absolute;width:62px;height:68px;z-index:4;transform-origin:50% 0%;""",
    """  position:absolute;width:calc(62px*var(--k));height:calc(68px*var(--k));z-index:4;transform-origin:50% 0%;""", tag='apple')

rep("""  position:absolute;width:0;z-index:4;border-left:2px dashed rgba(255,255,255,.92);""",
    """  position:absolute;width:0;z-index:4;border-left:calc(2px*var(--k)) dashed rgba(255,255,255,.92);""", tag='plumb')

rep("#newton{position:absolute;z-index:5;width:78px;height:172px;transform-origin:50% 100%;}",
    "#newton{position:absolute;z-index:5;width:calc(78px*var(--k));height:calc(172px*var(--k));transform-origin:50% 100%;}", tag='newton')

rep("""  position:absolute;left:50%;bottom:0;width:76px;height:16px;transform:translateX(-50%);""",
    """  position:absolute;left:50%;bottom:0;width:calc(76px*var(--k));height:calc(16px*var(--k));transform:translateX(-50%);""", tag='shadow')

rep("""#bulb{
  position:absolute;z-index:9;width:56px;height:56px;opacity:0;transform:translate(-50%,-50%) scale(.4);""",
"""#bulb{
  position:absolute;z-index:9;width:calc(56px*var(--k));height:calc(56px*var(--k));opacity:0;transform:translate(-50%,-50%) scale(.4);""", tag='bulb')

rep("""#bulb .g{
  position:absolute;left:10px;top:0;width:36px;height:36px;border-radius:50% 50% 45% 45%;
  background:radial-gradient(circle at 38% 32%,#fffdf0,#ffd94a 60%,#f0a72c);
  border:3px solid var(--ink);
}
#bulb .b{position:absolute;left:19px;top:34px;width:18px;height:12px;background:#9a8f80;border:3px solid var(--ink);}""",
"""#bulb .g{
  position:absolute;left:calc(10px*var(--k));top:0;
  width:calc(36px*var(--k));height:calc(36px*var(--k));border-radius:50% 50% 45% 45%;
  background:radial-gradient(circle at 38% 32%,#fffdf0,#ffd94a 60%,#f0a72c);
  border:calc(3px*var(--k)) solid var(--ink);
}
#bulb .b{position:absolute;left:calc(19px*var(--k));top:calc(34px*var(--k));
  width:calc(18px*var(--k));height:calc(12px*var(--k));background:#9a8f80;border:calc(3px*var(--k)) solid var(--ink);}""", tag='bulb-inner')

rep("#parrot{position:absolute;z-index:6;width:53px;height:130px;transform-origin:50% 100%;}",
    "#parrot{position:absolute;z-index:6;width:calc(53px*var(--k));height:calc(130px*var(--k));transform-origin:50% 100%;}", tag='parrot')

rep("#parrotSmug{position:absolute;left:113px;top:895px;width:107px;height:264px;z-index:2;pointer-events:none;}",
    "#parrotSmug{position:absolute;left:calc(var(--ox) + 113px*var(--k));\n"
    "  top:calc(var(--oy) + 895px*var(--k) + var(--gap));\n"
    "  width:calc(107px*var(--k));height:calc(264px*var(--k));z-index:2;pointer-events:none;}", tag='smug')

rep("""  position:absolute;left:60%;top:6px;transform:translate(0,-100%) scale(.85);opacity:0;
  background:#fff;border:3px solid var(--ink);border-radius:99px;padding:4px 12px;
  font-size:22px;font-weight:700;white-space:nowrap;transition:opacity .15s,transform .15s;""",
"""  position:absolute;left:60%;top:calc(6px*var(--k));transform:translate(0,-100%) scale(.85);opacity:0;
  background:#fff;border:calc(3px*var(--k)) solid var(--ink);border-radius:99px;
  padding:calc(4px*var(--k)) calc(12px*var(--k));
  font-size:calc(22px*var(--k));font-weight:700;white-space:nowrap;transition:opacity .15s,transform .15s;""", tag='bubble')

rep("#grass{position:absolute;left:97px;top:468px;width:686px;height:198px;z-index:2;pointer-events:none;}",
    "#grass{position:absolute;left:calc(var(--ox) + 97px*var(--k));top:calc(var(--oy) + 468px*var(--k));\n"
    "  width:calc(686px*var(--k));height:calc(198px*var(--k));z-index:2;pointer-events:none;}", tag='grass')

rep("#track{position:absolute;left:103px;top:650px;width:675px;pointer-events:none;}",
    "#track{position:absolute;left:calc(var(--ox) + 103px*var(--k));top:calc(var(--oy) + 650px*var(--k));\n"
    "  width:calc(675px*var(--k));pointer-events:none;}", tag='track')

rep("""  position:absolute;width:30px;height:30px;border-radius:50%;transform:translate(-50%,-50%);
  border:2.5px solid var(--ink);background:#fff;color:var(--ink);
  font-size:15px;line-height:25px;text-align:center;font-weight:800;
  box-shadow:2px 2px 0 rgba(0,0,0,.25);transition:all .16s;pointer-events:auto;""",
"""  position:absolute;width:calc(30px*var(--k));height:calc(30px*var(--k));border-radius:50%;transform:translate(-50%,-50%);
  border:calc(2.5px*var(--k)) solid var(--ink);background:#fff;color:var(--ink);
  font-size:calc(15px*var(--k));line-height:calc(25px*var(--k));text-align:center;font-weight:800;
  box-shadow:calc(2px*var(--k)) calc(2px*var(--k)) 0 rgba(0,0,0,.25);transition:all .16s;pointer-events:auto;""", tag='tick')

rep("""  position:absolute;width:112px;height:112px;transform:translate(-50%,-50%);z-index:9;""",
    """  position:absolute;width:calc(112px*var(--k));height:calc(112px*var(--k));transform:translate(-50%,-50%);z-index:9;""", tag='knob')

rep("#knob img{width:84px;height:84px;display:block;}",
    "#knob img{width:calc(84px*var(--k));height:calc(84px*var(--k));display:block;}", tag='knob-img')

rep("""#panel{
  position:absolute;left:200px;top:760px;width:550px;height:399px;z-index:8;
}""",
"""#panel{
  position:absolute;left:calc(var(--ox) + 200px*var(--k));
  top:calc(var(--oy) + 760px*var(--k) + var(--gap));
  width:calc(550px*var(--k));height:calc(399px*var(--k));z-index:8;
}""", tag='panel')

rep("""  position:absolute;left:42px;right:42px;top:38px;bottom:40px;""",
    """  position:absolute;left:calc(42px*var(--k));right:calc(42px*var(--k));
  top:calc(38px*var(--k));bottom:calc(40px*var(--k));""", tag='panelBody')

rep("""  flex:0 0 88px;display:flex;align-items:center;justify-content:center;
  font-family:"Georgia","Songti SC",serif;font-size:44px;font-weight:700;line-height:1.15;""",
"""  flex:0 0 calc(88px*var(--k));display:flex;align-items:center;justify-content:center;
  font-family:"Georgia","Songti SC",serif;font-size:calc(44px*var(--k));font-weight:700;line-height:1.15;""", tag='qText')

rep("#opts{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:14px;}",
    "#opts{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:calc(14px*var(--k));}", tag='opts')

rep("""  border:3px solid var(--ink);border-radius:14px;background:#fff;color:var(--ink);
  font-family:"Georgia","Songti SC",serif;font-size:44px;font-weight:700;""",
"""  border:calc(3px*var(--k)) solid var(--ink);border-radius:calc(14px*var(--k));background:#fff;color:var(--ink);
  font-family:"Georgia","Songti SC",serif;font-size:calc(44px*var(--k));font-weight:700;""", tag='opt')

# ============ 2) JS：W 固定，H 变；加设计基准与 layout() ============
rep("const W = 1080, H = 1546;", "const W = 1080;\nlet H = 1546;      // 由 layout() 按屏比例重算", tag='WH')

rep("""  newton: { feetY: 551, w: 78, h: 172, from: 175, to: 700, speed: 105 },

  slider: { trackX: 103, trackW: 675, trackY: 650, trackH: 92, knob: 84 },
  stopMin: 170, stopMax: 712,

  gravity: 2100,
  groundY: 551,
  headTop: 379, headH: 46, headW: 62,
""",
"""  appleH: 68,
  newton: { feetY: 551, w: 78, h: 172, from: 175, to: 700, speed: 105 },
  parrotW: 53, parrotH: 130,

  slider: { trackX: 103, trackW: 675, trackY: 650, trackH: 92, knob: 84 },
  stopMin: 170, stopMax: 712,

  gravity: 2100,
  groundY: 551,
  headTop: 379, headH: 46, headW: 62,
""", tag='cfg-add')

# 设计基准 + 布局函数，插在「适配」之前
rep("""/* ---------- 适配 ---------- */
function fit(){
  const vw = window.innerWidth, vh = window.innerHeight;
  const s = Math.min(vw / W, vh / H);
  const ox = Math.round((vw - W * s) / 2), oy = Math.round((vh - H * s) / 2);
  stage.style.transform = `translate(${ox}px, ${oy}px) scale(${s})`;
}
window.addEventListener('resize', fit);
window.addEventListener('orientationchange', () => setTimeout(fit, 180));""",
"""/* =========================================================
   自适应排版
   设计基准 = 图片1 的 1080 单位坐标（K=1 即设计稿原尺寸）
   内容包围盒 aspect 1.66 比手机(≈2.17)矮，等比缩放必留白；
   所以 K 取「宽度允许的最大值」，多出的高度分给：
     天空(38%) / 滑杆与答题卡之间的间隙(34%) / 底部留白(28%)
   ========================================================= */
const DSN = {
  box:   { l: 97, r: 830, t: -58, b: 1159 },   // 内容包围盒
  tree:  { x: 110, y: -58, w: 720, h: 569 },
  grass: { x: 97,  y: 468, w: 686, h: 198 },
  track: { x: 103, y: 650, w: 675, h: 92 },
  panel: { x: 200, y: 760, w: 550, h: 399 },
  smug:  { x: 113, y: 895, w: 107, h: 264 },
  newt:  { w: 78, h: 172, feetY: 551, from: 175, to: 700, speed: 105 },
  parrot:{ w: 53, h: 130 },
  apple: { w: 62, h: 68 },
  ax: [170, 272, 355, 470, 600, 712],
  ay: [108, 140, 175, 100, 145, 112],
  head:  { top: 379, h: 46, w: 62 },
  g0: 2100,
};

let K = 1, OX = 0, OY = 0, GAP = 0;
const Xd = d => OX + d * K;      // 设计坐标 -> 舞台坐标
const Yd = d => OY + d * K;

function layout(){
  const vw = Math.max(1, window.innerWidth), vh = Math.max(1, window.innerHeight);
  let Hl = Math.round(W * vh / vw);
  Hl = Math.max(1120, Math.min(3000, Hl));
  H = Hl;

  const bw = DSN.box.r - DSN.box.l, bh = DSN.box.b - DSN.box.t;
  const minTop = Hl * 0.015, minBot = Hl * 0.045;
  K = Math.min(W / bw, (Hl - minTop - minBot) / bh);

  const slack = Math.max(0, Hl - minTop - minBot - bh * K);
  const topMargin = minTop + slack * 0.38;
  GAP = slack * 0.34;

  OX = (W - bw * K) / 2 - DSN.box.l * K;
  OY = topMargin - DSN.box.t * K;

  stage.style.height = Hl + 'px';
  const st = stage.style;
  st.setProperty('--k', K.toFixed(5));
  st.setProperty('--ox', OX.toFixed(2) + 'px');
  st.setProperty('--oy', OY.toFixed(2) + 'px');
  st.setProperty('--gap', GAP.toFixed(2) + 'px');

  // 物理与交互全部走 CFG，这里按 K 重算
  CFG.appleW = DSN.apple.w * K;
  CFG.appleH = DSN.apple.h * K;
  CFG.appleX = DSN.ax.map(Xd);
  CFG.appleY = DSN.ay.map(Yd);
  CFG.newton = {
    feetY: Yd(DSN.newt.feetY), w: DSN.newt.w * K, h: DSN.newt.h * K,
    from: Xd(DSN.newt.from), to: Xd(DSN.newt.to), speed: DSN.newt.speed * K,
  };
  CFG.parrotW = DSN.parrot.w * K;
  CFG.parrotH = DSN.parrot.h * K;
  CFG.slider = {
    trackX: Xd(DSN.track.x), trackW: DSN.track.w * K, trackY: Yd(DSN.track.y),
    trackH: DSN.track.h * K, knob: 84 * K,
  };
  CFG.stopMin = Xd(DSN.ax[0]);
  CFG.stopMax = Xd(DSN.ax[5]);
  CFG.groundY = Yd(DSN.newt.feetY);
  CFG.headTop = Yd(DSN.head.top);
  CFG.headH = DSN.head.h * K;
  CFG.headW = DSN.head.w * K;
  CFG.gravity = DSN.g0 * K;
}

/* 重排后把场上元素挪到新坐标（不重建，保留题目与存活状态） */
function repositionScene(){
  if (!G.apples) return;
  G.apples.forEach((a, i) => {
    a.x = CFG.appleX[i]; a.y = CFG.appleY[i];
    a.el.style.left = (a.x - CFG.appleW / 2) + 'px';
    a.el.style.top = (a.y - 6 * K) + 'px';
    a.plumb.style.left = a.x + 'px';
    a.plumb.style.top = (a.y + 46 * K) + 'px';
    a.plumb.style.height = Math.max(0, CFG.groundY - a.y - 46 * K) + 'px';
  });
  const ty = CFG.slider.trackY + CFG.slider.trackH * .5;
  [...ticksEl.children].forEach((t, i) => {
    t.style.left = CFG.appleX[i] + 'px';
    t.style.top = ty + 'px';
  });
  if (G.selected >= 0) setKnob(G.selected, true);
  bulbEl.style.left = (G.newton.x + 8 * K) + 'px';
  bulbEl.style.top = (CFG.headTop - 34 * K) + 'px';
  updateNewton(0);
  updateParrot(0);
}

/* ---------- 适配 ---------- */
function fit(){
  layout();
  const vw = window.innerWidth, vh = window.innerHeight;
  const s = Math.min(vw / W, vh / H);
  const ox = Math.round((vw - W * s) / 2), oy = Math.round((vh - H * s) / 2);
  stage.style.transform = `translate(${ox}px, ${oy}px) scale(${s})`;
  repositionScene();
}
window.addEventListener('resize', fit);
window.addEventListener('orientationchange', () => setTimeout(fit, 180));""", tag='layout')

# ============ 3) 各处硬编码像素改为按 K ============
rep("    el.style.top = (CFG.appleY[i] - 6) + 'px';",
    "    el.style.top = (CFG.appleY[i] - 6 * K) + 'px';", tag='apple-top')
rep("""    pl.style.top = (CFG.appleY[i] + 46) + 'px';
    pl.style.height = (CFG.groundY - CFG.appleY[i] - 46) + 'px';""",
"""    pl.style.top = (CFG.appleY[i] + 46 * K) + 'px';
    pl.style.height = Math.max(0, CFG.groundY - CFG.appleY[i] - 46 * K) + 'px';""", tag='plumb-pos')

rep("""  parrotEl.style.left = '-26.5px';
  parrotEl.style.top = '-130px';""",
"""  parrotEl.style.left = (-CFG.parrotW / 2) + 'px';
  parrotEl.style.top = (-CFG.parrotH) + 'px';""", tag='parrot-pos')

rep("  G.falling = { ap, x: ap.x, y: ap.y + 34, v: 0, rot: 0, resolved: false };",
    "  G.falling = { ap, x: ap.x, y: ap.y + CFG.appleH / 2, v: 0, rot: 0, resolved: false };", tag='fall-init')

rep("""    bulbEl.style.left = (G.newton.x + 8) + 'px';
    bulbEl.style.top = (CFG.headTop - 34) + 'px';""",
"""    bulbEl.style.left = (G.newton.x + 8 * K) + 'px';
    bulbEl.style.top = (CFG.headTop - 34 * K) + 'px';""", tag='bulb-pos')

rep("""  f.ap.el.style.left = (f.x - CFG.appleW / 2) + 'px';
  f.ap.el.style.top = (f.y - 34) + 'px';""",
"""  f.ap.el.style.left = (f.x - CFG.appleW / 2) + 'px';
  f.ap.el.style.top = (f.y - CFG.appleH / 2) + 'px';""", tag='fall-pos')

rep("""  const inX = Math.abs(f.x - G.newton.x) < (CFG.headW / 2 + 24);
  const inY = f.y > CFG.headTop && f.y < CFG.headTop + CFG.headH + 12;""",
"""  const inX = Math.abs(f.x - G.newton.x) < (CFG.headW / 2 + 24 * K);
  const inY = f.y > CFG.headTop && f.y < CFG.headTop + CFG.headH + 12 * K;""", tag='tol')

io.open(p, 'w', encoding='utf8').write(s)
print('patched, delta bytes', len(s) - len(orig))
left = [l.strip() for l in s.splitlines()
        if re.search(r'(top|left|width|height):[^\n;]*\b\d{3}px', l) and 'var(--k)' not in l
        and not l.strip().startswith('/*')]
print('仍含三位数 px 的行：', len(left))
for l in left[:12]:
    print('   ', l[:110])
