"""Video 2: Spinal injury telework denied despite remote-capable job."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\rto-spinal-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I'm a federal budget analyst with a spinal injury and chronic headaches. I requested full-time telework and they denied it."},
    {"side": "received", "text": "What did they offer instead?"},
    {"side": "sent", "text": "Situational telework and my existing flex schedule. But my doctor wrote a detailed two-page letter saying the commute and office environment trigger flares lasting weeks."},
    {"side": "received", "text": "Is your job something you can do from home? Like is it computer-based?"},
    {"side": "sent", "text": "Yes! It's all computer work. Email and Teams. I even did it remotely during a temporary detail and it worked perfectly."},
    {"side": "received", "text": "So the job has already been performed remotely and your doctor says the commute is the barrier. What reason did they give for denying it?"},
    {"side": "sent", "text": "They said effective in-person alternatives were available. But they never actually explained what those alternatives would be."},
    {"side": "received", "text": "That's a major problem. They can't just say alternatives exist without identifying them. The interactive process requires them to actually engage with your specific limitations."},
    {"side": "sent", "text": "My direct supervisor even supports full-time telework for me. It's the agency reviewing officials above her who denied it."},
    {"side": "received", "text": "That gap between your supervisor's support and the agency denial is significant. Document your supervisor's position in writing."},
    {"side": "sent", "text": "I've used up all my leave on days I could have worked from home but couldn't drive to the office. I'm exhausted and intimidated by the whole process."},
    {"side": "received", "text": "You have strong grounds. Request reconsideration, look into alternative dispute resolution, or file an EEO complaint. Your leave depletion is evidence that the current arrangement isn't working."},
    {"side": "sent", "text": "I just have to prioritize my health at this point."},
    {"side": "received", "text": "Absolutely. And get your supervisor's support documented. A remote-capable job, a doctor's letter, and supervisor backing is a strong case. Please subscribe for more federal employee tips."},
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
