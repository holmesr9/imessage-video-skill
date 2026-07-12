"""Video 1: ME/CFS remote work accommodation challenged after management change."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\rto-cfs-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I've been working remotely four days a week for years because of my chronic fatigue syndrome. Now my new boss wants me in the office three days."},
    {"side": "received", "text": "Wait, you already had an approved accommodation? What changed?"},
    {"side": "sent", "text": "Nothing changed with my job or my health. I got a new supervisor and suddenly the disability office started pushing for more in-office days."},
    {"side": "received", "text": "That's not how it works. If the job duties haven't changed and the medical evidence is the same, they can't just revoke an accommodation because of a management change."},
    {"side": "sent", "text": "I told them that even one office day causes severe post-exertional malaise. Brain fog, pain, fatigue lasting for days. My doctors all say more than one day is unsafe."},
    {"side": "received", "text": "And what did the disability office say to your doctors' recommendations?"},
    {"side": "sent", "text": "They offered me a new chair. A chair. My condition has nothing to do with sitting. The commute and the environment are what trigger the crashes."},
    {"side": "received", "text": "That's a classic ineffective alternative. The ADA requires an accommodation that actually addresses your limitations, not just any random adjustment."},
    {"side": "sent", "text": "The stress from fighting this has caused two hospitalizations and episodes of anaphylaxis. The process itself is making me sicker."},
    {"side": "received", "text": "Document all of that. Every hospitalization, every flare caused by this dispute. That's evidence that the process is causing additional harm."},
    {"side": "sent", "text": "I asked them to explain what changed in my job that makes remote work an undue hardship now. They refused to answer."},
    {"side": "received", "text": "If they can't articulate an undue hardship, they don't have a legal basis to change your accommodation. Your former supervisor even confirmed it worked. Get everything in writing and consider filing an EEO complaint."},
    {"side": "sent", "text": "I just want to do my job. The arrangement was working for everyone."},
    {"side": "received", "text": "You have strong documentation on your side. A proven track record, doctor support, and no change in job duties. Don't give up. And please subscribe for more stories like this."},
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
