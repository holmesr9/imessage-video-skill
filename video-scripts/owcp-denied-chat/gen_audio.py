"""Generate voice-over audio for OWCP denied claims chat video."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\owcp-denied-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "My federal workers comp claim just got denied. I don't even understand why."},
    {"side": "received", "text": "Was it for a degenerative condition? Because that's one of the biggest traps right now."},
    {"side": "sent", "text": "Yeah, they said my back condition was degenerative and not work related. But it got way worse because of my job."},
    {"side": "received", "text": "That's exactly the problem. The law says a work related aggravation of a pre-existing condition is compensable. But OWCP keeps skipping that legal standard."},
    {"side": "sent", "text": "So they can't just deny it because it's degenerative?"},
    {"side": "received", "text": "No! If your work made it worse, that counts. But claims examiners are so buried right now they're processing files instead of actually adjudicating them."},
    {"side": "sent", "text": "That explains the denial letter. It was all boilerplate language that didn't even mention what my doctor said."},
    {"side": "received", "text": "That's a huge red flag. If the denial doesn't address your treating physician's actual findings, it's legally insufficient."},
    {"side": "sent", "text": "They also sent me to a second opinion doctor who barely examined me and gave me a lower impairment rating."},
    {"side": "received", "text": "Classic. OWCP leans heavily on those second opinion doctors and the district medical advisor. Meanwhile your treating physician's well-rationalized opinion gets ignored."},
    {"side": "sent", "text": "And now they're trying to push me into vocational rehab even though I just had surgery."},
    {"side": "received", "text": "That's one of the biggest systemic failures. They refer people to vocational rehab before accepting additional conditions, before upgrading post-surgical status, and before updating medical evidence."},
    {"side": "sent", "text": "So what should I do to protect myself?"},
    {"side": "received", "text": "Document everything. Watch for those red flags. No development letter before a denial, ignored evidence windows, and selective use of medical reports. Those are all grounds to challenge the decision."},
    {"side": "sent", "text": "This is so frustrating. I did everything right and still got denied."},
    {"side": "received", "text": "You're not alone. Most examiners are good people but overwhelmed. The system has structural shortcuts that lead to bad decisions. Know your rights and fight back. And please subscribe for more tips like this."},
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
