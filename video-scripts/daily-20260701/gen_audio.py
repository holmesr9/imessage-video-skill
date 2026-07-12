"""Generate voice-over audio for disability accommodation federal employee chat video."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\daily-20260701"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "My reasonable accommodation request got denied again. I don't understand. I submitted everything my doctor wrote."},
    {"side": "received", "text": "Again? This is the third denial, right? What reason did they give this time?"},
    {"side": "sent", "text": "Insufficient documentation. My doctor sent a four page letter explaining my condition. They say it's not enough."},
    {"side": "received", "text": "You were hired under Schedule A because of your disability. They brought you in knowing your needs. This doesn't make sense."},
    {"side": "sent", "text": "With RTO in full effect, supervisors are ignoring accommodations. My whole team got ordered back five days a week with no exceptions."},
    {"side": "received", "text": "The executive order exempted people with disabilities from the RTO mandate. Have you cited that to HR?"},
    {"side": "sent", "text": "Three times. They keep saying my role doesn't qualify for an exception. It's like talking to a wall."},
    {"side": "received", "text": "This is illegal. You need to file an EEOC complaint immediately."},
    {"side": "sent", "text": "I know. But I'm worried it won't matter. My supervisor basically told me my position is under review."},
    {"side": "received", "text": "Under review how? How much time is left on your probationary period?"},
    {"side": "sent", "text": "Four weeks. They can fire me without any reason right now. I think they're just going to wait me out."},
    {"side": "received", "text": "Then you need to move faster. File the EEOC complaint this week. Get a federal employment attorney on the phone today."},
    {"side": "sent", "text": "I have an appointment Thursday. I just never thought this would happen to me. The federal government was supposed to be the safe option."},
    {"side": "received", "text": "What they're doing is retaliation. Denying accommodation and then forcing you out is a pattern and courts are noticing."},
    {"side": "sent", "text": "I keep thinking about all the other Schedule A employees who lost their jobs last year. I feel like I'm next and I don't know how to stop it."},
    {"side": "received", "text": "You're not alone in this. Go to that appointment Thursday. Keep documenting everything. And subscribe below for more stories like this."},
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
