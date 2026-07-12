"""Generate voice-over audio for OWCP CA1 vs CA2 chat video."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\owcp-ca1-ca2-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "I need help. I filed a CA1 for my injury but now I'm wondering if I should have filed a CA2 instead."},
    {"side": "received", "text": "OK tell me what happened. A CA1 is for a traumatic injury, one specific event. A CA2 is for occupational disease, something that develops over time."},
    {"side": "sent", "text": "Last May I was pulling a heavy Gaylord and got immediate pain in my neck. I told my supervisor and went home. The doctor said it was a strain."},
    {"side": "received", "text": "That first incident sounds like a classic CA1. One event, one moment, immediate pain. What happened after that?"},
    {"side": "sent", "text": "The pain went away after a few weeks. But months later I was pulling an APC and my left shoulder popped. Pain shot down my arm."},
    {"side": "received", "text": "That second incident is also a CA1. But here's the thing. If your neck and shoulder got worse over time from repeated heavy lifting, you might also have a CA2 claim for the cumulative damage."},
    {"side": "sent", "text": "My supervisor kept making me lift and pull things even after the doctor put me on light duty restrictions."},
    {"side": "received", "text": "That's a huge problem. Your supervisor violated your medical restrictions. That needs to be documented and reported. Did you tell your union?"},
    {"side": "sent", "text": "I told the union but nothing happened. Then two months later EEOC told me my supervisor did the wrong procedure. She should have given me DOL paperwork."},
    {"side": "received", "text": "Your supervisor was supposed to give you CA1 or CA2 forms and report it to OWCP. That failure to report is a serious issue and it delayed your entire claim."},
    {"side": "sent", "text": "Now I have two bulging discs in my neck and a torn rotator cuff with nerve damage. The doctor says I can't go back to my old job. I'm totally disabled."},
    {"side": "received", "text": "You need to make sure all of those conditions are accepted on your claim. The bulging discs, the rotator cuff tear, and the nerve damage. If they're not formally accepted, OWCP can deny treatment and compensation for them."},
    {"side": "sent", "text": "I haven't worked in five months and they keep denying me. My claims examiner even deletes my calls from ecomp."},
    {"side": "received", "text": "Deleting calls from ecomp is a massive red flag. Document every call attempt with screenshots, dates, and times. That could be evidence of obstruction."},
    {"side": "sent", "text": "So what should I do right now?"},
    {"side": "received", "text": "First, get a federal workers comp representative or attorney. Second, file for reconsideration or appeal the denials. Third, make sure your doctor writes a detailed report connecting all your conditions to the work injuries. And document everything your supervisor and examiner have done. Please subscribe for more OWCP tips."},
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
