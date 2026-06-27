"""Build the LIGHT Reddit-story composition from REAL measured layout (layout.json).
- Header: 'Reddit Stories' with back chevron + menu
- Each message: sender name + bubble; received messages also get an avatar
- Bottom-anchored scroll using real measurements (no drift)
- CTA: opaque centered card over a dimming scrim (cannot overlap a bubble)"""
import json

PROJ = r"C:\Users\holme\skill\videos\heating-pad-chat"
NAME_SENT = "Lisa"
NAME_RECV = "Jen"
AVATAR_RECV = "J"

with open(PROJ + r"\audio\timing.json") as f:
    data = json.load(f)
with open(PROJ + r"\layout.json") as f:
    layout = json.load(f)

total = data["total"]
msgs = data["messages"]
assert len(msgs) == len(layout)

CHAT_AREA_H = 1540
BOTTOM_MARGIN = 40
CONTENT_H = layout[-1]["bottom"] + 40

def target_y(i):
    return round((CHAT_AREA_H - BOTTOM_MARGIN) - layout[i]["bottom"], 1)

cta_start = round(total - 2.5, 1)

msg_els, typing_els, audio_els, js_entries = [], [], [], []

for i, m in enumerate(msgs):
    n = f"{i+1:02d}"
    side = m["side"]
    top = layout[i]["top"]
    bottom = layout[i]["bottom"]
    remain = round(total - m["msg_start"], 2)
    name = NAME_SENT if side == "sent" else NAME_RECV
    te = (m["text"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
          .replace("'", "&#39;").replace('"', "&quot;"))

    if side == "received":
        inner = (f'<div class="avatar">{AVATAR_RECV}</div>'
                 f'<div class="msg-col"><div class="sender-name">{name}</div>'
                 f'<div class="bubble">{te}</div></div>')
        typing_inner = (f'<div class="avatar">{AVATAR_RECV}</div>'
                        f'<div class="typing-indicator">'
                        f'<div class="typing-dot" id="td{n}-1"></div>'
                        f'<div class="typing-dot" id="td{n}-2"></div>'
                        f'<div class="typing-dot" id="td{n}-3"></div></div>')
    else:
        inner = (f'<div class="msg-col"><div class="sender-name">{name}</div>'
                 f'<div class="bubble">{te}</div></div>')
        typing_inner = (f'<div class="typing-indicator sent-typing">'
                        f'<div class="typing-dot" id="td{n}-1"></div>'
                        f'<div class="typing-dot" id="td{n}-2"></div>'
                        f'<div class="typing-dot" id="td{n}-3"></div></div>')

    msg_els.append(
        f'        <div id="msg-{n}" class="clip msg-abs message-row {side}" '
        f'data-start="{m["msg_start"]}" data-duration="{remain}" data-track-index="{i+1}" '
        f'style="top:{top}px; visibility:hidden;">{inner}</div>'
    )
    # typing sits with its bottom ~ message bottom (transient)
    typing_top = bottom - 92
    typing_els.append(
        f'        <div id="typing-{n}" class="msg-abs message-row {side}" '
        f'style="top:{typing_top}px; visibility:hidden;">{typing_inner}</div>'
    )
    audio_els.append(
        f'      <audio id="a{n}" class="clip" data-start="{m["msg_start"]}" '
        f'data-duration="{m["audio_dur"]}" data-track-index="{21+i}" '
        f'src="audio/{m["id"]}.wav" muted></audio>'
    )
    js_entries.append(
        f'        {{ n: "{n}", typing: {m["typing_start"]}, appear: {m["msg_start"]}, targetY: {target_y(i)} }}'
    )

initial_y = target_y(0)

CSS = (
    '* { margin:0; padding:0; box-sizing:border-box; }\n'
    'html, body { margin:0; width:1080px; height:1920px; overflow:hidden; background:#fff; }\n'
    'body { font-family:"Inter",sans-serif; }\n'
    ':root { --bg:#FFFFFF; --blue:#007AFF; --recv:#E9E9EB; --ink:#000000; --sub:#8E8E93; --line:#D1D1D6; }\n'
    '#stage { position:relative; width:1080px; height:1920px; background:var(--bg); overflow:hidden; }\n'
    '.status-bar { position:absolute; top:0; left:0; right:0; height:100px; display:flex; align-items:center; justify-content:space-between; padding:40px 50px 0; color:var(--ink); font-size:32px; font-weight:600; z-index:10; background:var(--bg); }\n'
    '.nav-bar { position:absolute; top:100px; left:0; right:0; height:120px; display:flex; align-items:center; justify-content:center; border-bottom:1px solid var(--line); z-index:10; background:var(--bg); }\n'
    '.nav-title { font-size:38px; font-weight:700; color:var(--ink); }\n'
    '.nav-back { position:absolute; left:40px; top:50%; transform:translateY(-50%); color:var(--blue); font-size:44px; }\n'
    '.nav-menu { position:absolute; right:46px; top:50%; transform:translateY(-50%); color:var(--blue); font-size:40px; letter-spacing:2px; }\n'
    '.chat-area { position:absolute; top:220px; left:0; right:0; height:1540px; overflow:hidden; }\n'
    '#chat-scroll { position:absolute; top:0; left:0; width:1080px; height:' + str(CONTENT_H) + 'px; }\n'
    '.msg-abs { position:absolute; left:36px; right:36px; display:flex; gap:16px; align-items:flex-end; }\n'
    '.message-row.received { justify-content:flex-start; }\n'
    '.message-row.sent { justify-content:flex-end; }\n'
    '.avatar { width:56px; height:56px; border-radius:50%; background:linear-gradient(135deg,#A8A8B0,#7C7C84); display:flex; align-items:center; justify-content:center; color:#fff; font-size:24px; font-weight:600; flex-shrink:0; }\n'
    '.msg-col { display:flex; flex-direction:column; max-width:680px; }\n'
    '.message-row.sent .msg-col { align-items:flex-end; }\n'
    '.message-row.received .msg-col { align-items:flex-start; }\n'
    '.sender-name { font-size:22px; color:var(--sub); font-weight:500; margin:0 14px 6px; }\n'
    '.bubble { padding:24px 32px; font-size:34px; line-height:1.4; border-radius:32px; }\n'
    '.received .bubble { background:var(--recv); color:var(--ink); border-bottom-left-radius:8px; }\n'
    '.sent .bubble { background:var(--blue); color:#fff; border-bottom-right-radius:8px; }\n'
    '.typing-indicator { display:flex; align-items:center; gap:10px; padding:26px 34px; background:var(--recv); border-radius:32px; border-bottom-left-radius:8px; width:fit-content; }\n'
    '.typing-indicator.sent-typing { background:var(--blue); border-bottom-left-radius:32px; border-bottom-right-radius:8px; }\n'
    '.typing-dot { width:16px; height:16px; border-radius:50%; background:#9A9AA0; }\n'
    '.input-bar { position:absolute; bottom:0; left:0; right:0; height:160px; display:flex; align-items:center; padding:0 36px; gap:20px; border-top:1px solid var(--line); background:var(--bg); z-index:10; }\n'
    '.input-field { flex:1; height:80px; border-radius:40px; border:1px solid var(--line); background:transparent; padding:0 32px; color:var(--sub); font-size:34px; display:flex; align-items:center; }\n'
    '.send-btn { width:72px; height:72px; border-radius:50%; background:var(--blue); display:flex; align-items:center; justify-content:center; }\n'
    '.send-arrow { color:#fff; font-size:36px; font-weight:700; }\n'
    # CTA: opaque card over a dimming scrim -> never overlaps a bubble
    '#cta-scrim { position:absolute; top:0; left:0; right:0; bottom:0; background:rgba(0,0,0,0.55); z-index:30; }\n'
    '.cta-card { position:absolute; top:50%; left:50%; transform:translate(-50%,-50%); width:780px; background:#fff; border-radius:48px; padding:80px 70px; display:flex; flex-direction:column; align-items:center; gap:28px; box-shadow:0 30px 80px rgba(0,0,0,0.4); z-index:31; }\n'
    '.cta-text { color:var(--ink); font-size:50px; font-weight:700; text-align:center; line-height:1.3; }\n'
    '.cta-arrow { font-size:72px; color:var(--blue); }\n'
)

def block(lst):
    return "\n".join(lst)

html = (
    '<!doctype html>\n<html lang="en">\n  <head>\n'
    '    <meta charset="UTF-8" />\n'
    '    <meta name="viewport" content="width=1080, height=1920" />\n'
    '    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>\n'
    '    <style>\n' + CSS + '    </style>\n  </head>\n  <body>\n'
    f'    <div id="stage" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">\n\n'
    '      <div class="status-bar"><span>9:41</span>'
    '<div style="display:flex;gap:12px;align-items:center;">'
    '<span style="font-size:28px">&#9679;&#9679;&#9679;&#9679;&#9675;</span>'
    '<span style="font-size:28px">&#128267;</span></div></div>\n\n'
    '      <div class="nav-bar"><span class="nav-back">&#8249;</span>'
    '<span class="nav-title">Reddit Stories</span>'
    '<span class="nav-menu">&#8943;</span></div>\n\n'
    '      <div class="chat-area" data-layout-allow-overflow="true" data-layout-allow-overlap="true" data-layout-allow-occlusion="true">\n'
    '        <div id="chat-scroll" data-layout-allow-overflow="true">\n\n'
    + block(typing_els) + "\n\n" + block(msg_els) + "\n\n"
    '        </div>\n      </div>\n\n'
    + block(audio_els) + "\n\n"
    f'      <div id="cta-scrim" class="clip" data-start="{cta_start}" data-duration="{round(total-cta_start,2)}" data-track-index="59" style="visibility:hidden;"></div>\n'
    f'      <div id="cta-card" class="clip cta-card" data-start="{cta_start}" data-duration="{round(total-cta_start,2)}" data-track-index="60" style="visibility:hidden;">\n'
    '        <div class="cta-text">Please subscribe by clicking below!</div>\n'
    '        <div class="cta-arrow">&#11015;</div>\n      </div>\n\n'
    '      <div class="input-bar"><div class="input-field"><span>iMessage</span></div>'
    '<div class="send-btn"><span class="send-arrow">&uarr;</span></div></div>\n\n'
    '    </div>\n\n'
    '    <script>\n'
    '      window.__timelines = window.__timelines || {};\n'
    '      var tl = gsap.timeline({ paused: true });\n\n'
    '      var msgs = [\n' + ",\n".join(js_entries) + "\n      ];\n\n"
    '      function addTypingDots(tl, n, startTime, duration) {\n'
    '        tl.set("#typing-" + n, { autoAlpha: 1 }, startTime);\n'
    '        var loops = Math.ceil(duration / 0.6);\n'
    '        for (var i = 0; i < loops; i++) {\n'
    '          var t = startTime + i * 0.6;\n'
    '          tl.to("#td"+n+"-1", { y:-8, duration:0.2, yoyo:true, repeat:1, ease:"sine.inOut" }, t);\n'
    '          tl.to("#td"+n+"-2", { y:-8, duration:0.2, yoyo:true, repeat:1, ease:"sine.inOut" }, t+0.15);\n'
    '          tl.to("#td"+n+"-3", { y:-8, duration:0.2, yoyo:true, repeat:1, ease:"sine.inOut" }, t+0.3);\n'
    '        }\n'
    '        tl.set("#typing-" + n, { autoAlpha: 0 }, startTime + duration);\n'
    '      }\n\n'
    '      for (var i = 0; i < msgs.length; i++) { tl.set("#msg-" + msgs[i].n, { autoAlpha: 0 }, 0); }\n'
    '      tl.set("#cta-scrim", { autoAlpha: 0 }, 0);\n'
    '      tl.set("#cta-card", { autoAlpha: 0, scale: 0.9 }, 0);\n'
    f'      tl.set("#chat-scroll", {{ y: {initial_y} }}, 0);\n\n'
    '      for (var i = 0; i < msgs.length; i++) {\n'
    '        var m = msgs[i];\n'
    '        var typingDur = m.appear - m.typing;\n'
    '        tl.to("#chat-scroll", { y: m.targetY, duration: 0.4, ease: "power2.out", overwrite: "auto" }, m.typing);\n'
    '        addTypingDots(tl, m.n, m.typing, typingDur);\n'
    '        tl.fromTo("#msg-" + m.n, { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.35, ease: "power2.out" }, m.appear);\n'
    '      }\n\n'
    f'      tl.to("#cta-scrim", {{ autoAlpha: 1, duration: 0.4 }}, {cta_start});\n'
    f'      tl.fromTo("#cta-card", {{ autoAlpha: 0, scale: 0.9 }}, {{ autoAlpha: 1, scale: 1, duration: 0.5, ease: "back.out(1.6)" }}, {cta_start});\n'
    f'      tl.to("#cta-card .cta-arrow", {{ y: 12, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {round(cta_start+0.5,1)});\n\n'
    '      tl.seek(0);\n'
    '      window.__timelines["main"] = tl;\n'
    '    </script>\n  </body>\n</html>\n'
)

with open(PROJ + r"\index.html", "w", encoding="utf-8") as f:
    f.write(html)

print(f"Light Reddit-style composition written. Duration {total}s, content {CONTENT_H}px")
