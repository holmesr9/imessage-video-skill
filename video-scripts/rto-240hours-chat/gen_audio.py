"""Video 4: CDC hybrid approval capped at 240 hours."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\rto-240hours-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I finally got my telework accommodation approved at CDC after fighting for it since 2024. But there's a catch."},
    {"side": "received", "text": "What kind of catch? You said it was approved."},
    {"side": "sent", "text": "The approval says telework up to 240 hours. CDC is interpreting that as a total pool, not an ongoing schedule. At four telework days per pay period, that runs out in three months."},
    {"side": "received", "text": "Wait, so they approved a hybrid schedule but put a lifetime cap on the hours? That defeats the whole purpose."},
    {"side": "sent", "text": "Exactly. We went through the interactive process, reached a compromise of four telework days per pay period, and it took two years to get an Assistant Secretary to sign off."},
    {"side": "received", "text": "Two years? And now they're saying the accommodation expires after three months of use?"},
    {"side": "sent", "text": "That's what leadership is claiming. I don't know if it's a drafting error, an administrative limit that needs renewal, or if they did it intentionally."},
    {"side": "received", "text": "This is a huge issue. The interactive process led to a recurring hybrid schedule. A 240-hour cap turns that into a temporary benefit. Those are two completely different things."},
    {"side": "sent", "text": "My medical condition isn't going away in three months. The accommodation needs to be ongoing."},
    {"side": "received", "text": "You need to get clarification in writing. Ask whether the 240 hours was meant to be a cap or a renewal period. And compare it to what was discussed during the interactive process."},
    {"side": "sent", "text": "I feel like I won the battle but I'm about to lose the war."},
    {"side": "received", "text": "Don't let ambiguous language undo two years of fighting. Get the approval language reviewed by an attorney or your union. The intent of the interactive process matters. And please subscribe for more."},
]

VOICE_SENT = "af_jessica"
VOICE_RECV = "af_heart"
TYPING_DUR = 1.0
GAP = 0.5

def main():
    from kokoro_onnx import Kokoro
    kokoro = Kokoro(r"C:\Users\holme\.voicebox\models\kokoro-onnx\kokoro-v1_0.onnx", r"C:\Users\holme\.voicebox\models\kokoro-onnx\voices-v1_0.bin")
    t = 0.2
    timing_msgs = []
    for i, m in enumerate(MESSAGES):
        n = f"msg{i+1:02d}"
        voice = VOICE_SENT if m["side"] == "sent" else VOICE_RECV
        samples, sr = kokoro.create(m["text"], voice=voice, speed=1.0, lang="en-us")
        sf.write(os.path.join(AUDIO_DIR, f"{n}.wav"), samples, sr)
        audio_dur = round(len(samples) / sr, 2)
        typing_start = round(t, 2); t += TYPING_DUR; msg_start = round(t, 2); t += audio_dur + GAP
        timing_msgs.append({"id": n, "voice": voice, "side": m["side"], "text": m["text"], "audio_dur": audio_dur, "typing_start": typing_start, "msg_start": msg_start})
        print(f"  {n}: {audio_dur}s")
    total = round(t + 2.0, 2)
    with open(os.path.join(AUDIO_DIR, "timing.json"), "w") as f: json.dump({"total": total, "messages": timing_msgs}, f, indent=2)
    print(f"Done. Total: {total}s")
main()
