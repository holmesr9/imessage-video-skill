"""Generate measure.html in the LIGHT Reddit-story style (avatar + sender name + bubble),
all messages visible in normal flow. Playwright reads the real offsetTop/height per row."""
import json

PROJ = r"C:\Users\holme\skill\videos\heating-pad-chat"
NAME_SENT = "Lisa"
NAME_RECV = "Jen"
AVATAR_RECV = "J"

with open(PROJ + r"\audio\timing.json") as f:
    msgs = json.load(f)["messages"]

rows = []
for i, m in enumerate(msgs):
    n = f"{i+1:02d}"
    side = m["side"]
    name = NAME_SENT if side == "sent" else NAME_RECV
    te = (m["text"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
          .replace("'", "&#39;").replace('"', "&quot;"))
    if side == "received":
        inner = (f'<div class="avatar">{AVATAR_RECV}</div>'
                 f'<div class="msg-col"><div class="sender-name">{name}</div>'
                 f'<div class="bubble">{te}</div></div>')
    else:
        inner = (f'<div class="msg-col"><div class="sender-name">{name}</div>'
                 f'<div class="bubble">{te}</div></div>')
    rows.append(f'      <div id="row-{n}" class="message-row {side}">{inner}</div>')

CSS = (
    '* { margin:0; padding:0; box-sizing:border-box; }\n'
    'html,body { width:1080px; background:#fff; }\n'
    'body { font-family:"Inter",sans-serif; }\n'
    '#chat-scroll { width:1080px; padding:40px 36px; display:flex; flex-direction:column; gap:28px; }\n'
    '.message-row { display:flex; width:100%; gap:16px; align-items:flex-end; }\n'
    '.message-row.received { justify-content:flex-start; }\n'
    '.message-row.sent { justify-content:flex-end; }\n'
    '.avatar { width:56px; height:56px; border-radius:50%; background:linear-gradient(135deg,#A8A8B0,#7C7C84); display:flex; align-items:center; justify-content:center; color:#fff; font-size:24px; font-weight:600; flex-shrink:0; }\n'
    '.msg-col { display:flex; flex-direction:column; max-width:680px; }\n'
    '.message-row.sent .msg-col { align-items:flex-end; }\n'
    '.message-row.received .msg-col { align-items:flex-start; }\n'
    '.sender-name { font-size:22px; color:#8E8E93; font-weight:500; margin:0 14px 6px; }\n'
    '.bubble { padding:24px 32px; font-size:34px; line-height:1.4; border-radius:32px; }\n'
    '.received .bubble { background:#E9E9EB; color:#000; border-bottom-left-radius:8px; }\n'
    '.sent .bubble { background:#007AFF; color:#fff; border-bottom-right-radius:8px; }\n'
)

html = (
    '<!doctype html><html><head><meta charset="UTF-8"/>\n<style>\n' + CSS +
    '</style></head><body>\n  <div id="chat-scroll">\n'
    + "\n".join(rows) + "\n  </div>\n</body></html>\n"
)

with open(PROJ + r"\measure.html", "w", encoding="utf-8") as f:
    f.write(html)
print("measure.html (Reddit light style) written with", len(msgs), "rows")
