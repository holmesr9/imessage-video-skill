"""Video 5: Telework denied then overturned after year-long appeal."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\rto-appeal-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I just got my telework accommodation approved after fighting for it for over a year. Management denied it and I appealed to the reasonable accommodation committee."},
    {"side": "received", "text": "And the committee overturned the denial? That's amazing!"},
    {"side": "sent", "text": "Yes! They granted me 100 percent telework. But here's the thing. The formal memo hasn't reached my management yet."},
    {"side": "received", "text": "So do you start teleworking or do you keep going into the office?"},
    {"side": "sent", "text": "That's exactly my dilemma. The accommodation contact emailed me the decision and the effective date. But without the memo in my supervisor's hands, I'm afraid of getting in trouble."},
    {"side": "received", "text": "That's a valid concern. If management hasn't received the official paperwork, they could try to discipline you for not reporting onsite."},
    {"side": "sent", "text": "And going to the office is still physically difficult. My leave is running low and the relationship with management is hostile."},
    {"side": "received", "text": "Can you get the accommodation contact to send the decision directly to your supervisor? Or at least confirm in writing that you're authorized to begin teleworking?"},
    {"side": "sent", "text": "I'm working on that. I just got the committee's concurrence and instructions to modify my telework agreement."},
    {"side": "received", "text": "Good. Get that modification done as fast as possible. Once the telework agreement is updated, management has to comply."},
    {"side": "sent", "text": "I had to fight every single step of the way. Denial, appeal, waiting, more waiting, and now this administrative gap."},
    {"side": "received", "text": "But you won. That matters. Your persistence paid off. For everyone going through this, document everything, appeal every denial, and don't give up. It can be overturned. Please subscribe for more success stories."},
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
