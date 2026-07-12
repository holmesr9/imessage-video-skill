"""Generate voice-over audio for retire now or wait chat video."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\retire-now-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I'm 63 with 8 years of federal service. I started late in my career and I'm getting fed up. Should I just retire now?"},
    {"side": "received", "text": "Before you decide, do you know what happens if you hit 10 years?"},
    {"side": "sent", "text": "Not really. I know more years means a bigger annuity, but is there something specific about 10?"},
    {"side": "received", "text": "Yes! 10 years is the magic number for FERS. With less than 10, you don't qualify for a deferred retirement annuity if you leave before your minimum retirement age."},
    {"side": "sent", "text": "Wait, so if I leave now with 8 years I get nothing?"},
    {"side": "received", "text": "Not nothing, but you'd only get a refund of your retirement contributions. You'd lose the government's matching portion and the annuity entirely."},
    {"side": "sent", "text": "That sounds like a big deal. What do I get if I make it to 10?"},
    {"side": "received", "text": "At 10 years and age 62 or older, you qualify for an immediate unreduced FERS annuity. That's a monthly check for the rest of your life."},
    {"side": "sent", "text": "A monthly check for life? How much are we talking?"},
    {"side": "received", "text": "Under FERS it's one percent times your high-three average salary times your years of service. So 10 years at say 80 thousand would be about 800 dollars a month."},
    {"side": "sent", "text": "800 a month isn't huge but that adds up over 20 plus years of retirement."},
    {"side": "received", "text": "Exactly. And there's more. At 10 years you also qualify to keep your Federal Employee Health Benefits into retirement. That alone is worth thousands a year."},
    {"side": "sent", "text": "I can keep my health insurance? That's actually a huge deal."},
    {"side": "received", "text": "It really is. The government keeps paying their share of the premium. Without it you'd be buying insurance on the open market until Medicare kicks in."},
    {"side": "sent", "text": "OK you're convincing me. Two more years of frustration might be worth it."},
    {"side": "received", "text": "Think of it this way. Two years of patience could mean a lifetime pension plus health coverage. That's a pretty good trade. And please subscribe for more retirement tips!"},
]

VOICE_SENT = "af_jessica"
VOICE_RECV = "af_heart"
TYPING_DUR = 1.0
GAP = 0.5

def main():
    from kokoro_onnx import Kokoro
    kokoro = Kokoro(
        r"C:\Users\holme\.voicebox\models\kokoro-onnx\kokoro-v1_0.onnx",
        r"C:\Users\holme\.voicebox\models\kokoro-onnx\voices-v1_0.bin",
    )

    t = 0.2
    timing_msgs = []
    for i, m in enumerate(MESSAGES):
        n = f"msg{i+1:02d}"
        voice = VOICE_SENT if m["side"] == "sent" else VOICE_RECV
        samples, sr = kokoro.create(m["text"], voice=voice, speed=1.0, lang="en-us")
        wav_path = os.path.join(AUDIO_DIR, f"{n}.wav")
        sf.write(wav_path, samples, sr)
        audio_dur = round(len(samples) / sr, 2)

        typing_start = round(t, 2)
        t += TYPING_DUR
        msg_start = round(t, 2)
        t += audio_dur + GAP

        timing_msgs.append({
            "id": n, "voice": voice, "side": m["side"], "text": m["text"],
            "audio_dur": audio_dur, "typing_start": typing_start, "msg_start": msg_start,
        })
        print(f"  {n}: {audio_dur}s  (typing@{typing_start}, appear@{msg_start})")

    total = round(t + 2.0, 2)
    with open(os.path.join(AUDIO_DIR, "timing.json"), "w") as f:
        json.dump({"total": total, "messages": timing_msgs}, f, indent=2)
    print(f"Done. Total duration: {total}s")

main()
