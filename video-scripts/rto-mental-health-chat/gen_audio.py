"""Video 3: Mental health recovery, remote work denied, private office proposed."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\rto-mental-health-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I was on short-term disability for months getting intensive mental health treatment. Now I'm trying to come back and I asked for remote work as an accommodation."},
    {"side": "received", "text": "What kind of work do you do? Is it something you could do from home?"},
    {"side": "sent", "text": "Data entry and billing. Everything is on the computer. My team coordinates through Teams and my managers are in different states. There's zero reason to be in the office."},
    {"side": "received", "text": "And other people in the same role are already working remotely?"},
    {"side": "sent", "text": "Yes! Some of them work remote for non-medical reasons. But when I asked for it as an accommodation, they said no."},
    {"side": "received", "text": "That's a red flag. If they allow remote work for convenience but deny it as a medical accommodation, that's potentially discriminatory."},
    {"side": "sent", "text": "My therapist wrote a letter saying returning to the office creates emotional and psychological risks that could undo my treatment progress."},
    {"side": "received", "text": "What was the company's response to that?"},
    {"side": "sent", "text": "Nothing for two months. I had to escalate all the way to a corporate VP before anyone even responded. Then they offered me a private office instead."},
    {"side": "received", "text": "Is a private office available?"},
    {"side": "sent", "text": "No! Every private office is occupied. So they'd have to move someone out, which would make me feel terrible and create tension with coworkers."},
    {"side": "received", "text": "So the alternative they proposed is both impractical and doesn't address the limitation your doctor identified. That's not a good faith accommodation."},
    {"side": "sent", "text": "A disability rights attorney got involved and asked for temporary remote work while the process continues. They still haven't approved it."},
    {"side": "received", "text": "Keep pushing. The two-month delay, the impractical alternative, and denying what others get for convenience are all strong points. Document everything and don't give up. Subscribe for more accommodation stories."},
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
