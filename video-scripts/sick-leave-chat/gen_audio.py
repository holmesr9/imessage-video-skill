"""Generate voice-over audio for sick leave retirement chat video."""
import json, os, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\sick-leave-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "Girl, I just realized I have 1,800 hours of sick leave banked up."},
    {"side": "received", "text": "Wait, eighteen hundred? How long have you been saving that?"},
    {"side": "sent", "text": "My whole career basically. I've been blessed with no major health issues. No surgeries, nothing."},
    {"side": "received", "text": "That's amazing. So what happens to all that sick leave when you retire?"},
    {"side": "sent", "text": "That's what I'm trying to figure out. I'm only two years from retirement and I heard sick leave can add time to your service computation date."},
    {"side": "received", "text": "Yes! That's real. Unused sick leave gets added to your total creditable service when you retire under FERS."},
    {"side": "sent", "text": "So it actually counts toward my years of service? Like it could bump up my annuity?"},
    {"side": "received", "text": "Exactly. They convert your sick leave hours into months and days of service. It doesn't help you become eligible to retire, but it increases your annuity calculation."},
    {"side": "sent", "text": "Okay so how does the math work? How many hours equals a month?"},
    {"side": "received", "text": "Under FERS it's about 174 hours per month. So 1,800 hours would be roughly 10 extra months of service credit."},
    {"side": "sent", "text": "Ten extra months? That's almost another whole year on my annuity!"},
    {"side": "received", "text": "Exactly. And at one percent per year, that could be a noticeable bump in your monthly check for the rest of your life."},
    {"side": "sent", "text": "So the smart move is to not burn it just because I can?"},
    {"side": "received", "text": "Right. Some people go on a sick leave spree before retirement and it actually costs them money. Every hour you use is an hour that doesn't count toward your annuity."},
    {"side": "sent", "text": "Wow. I'm so glad I asked. I almost started using it for random days off."},
    {"side": "received", "text": "Save it! That sick leave balance is literally worth thousands of dollars in retirement income. And please subscribe for more tips like this."},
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
