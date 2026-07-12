"""Generate voice-over audio for whistleblower chat video."""
import json, os, asyncio, soundfile as sf

PROJ = r"C:\Users\holme\skill\videos\whistleblower-chat"
AUDIO_DIR = os.path.join(PROJ, "audio")

MESSAGES = [
    {"side": "sent", "text": "It's been 8 months since I blew the whistle. I'm starting to snap."},
    {"side": "received", "text": "8 months? That's insane. What's going on?"},
    {"side": "sent", "text": "I have to go to work every day and interact with people I know committed crimes. Crimes that hurt people. And I have to pretend everything is fine."},
    {"side": "received", "text": "That sounds absolutely brutal. How are you holding up?"},
    {"side": "sent", "text": "I'm not. I got counseled for acting unprofessional. But the only reason I snapped is because I'm breaking inside."},
    {"side": "received", "text": "That's not who you are though. You know that right?"},
    {"side": "sent", "text": "I know. I know better. This is just the hardest endurance test I've ever been through."},
    {"side": "received", "text": "Have you talked to anyone? Like a therapist?"},
    {"side": "sent", "text": "Yeah I see my therapist on Wednesday. The first couple months were rough. Then I felt okay. But this last month has been really bad."},
    {"side": "received", "text": "Brother, please don't stop going. Those feelings you're describing? The anger, the pain? Those are signs you need help."},
    {"side": "sent", "text": "I'm filled with anger because to me there was no other option. I had to do what was right. And now doing what was right is making me go insane."},
    {"side": "received", "text": "No shame in needing a hand. The only shame is letting this eat you up without getting help."},
    {"side": "sent", "text": "I wish I was better at compartmentalizing. I see why people develop nervous disorders and ulcers under this kind of stress."},
    {"side": "received", "text": "Make sure you document everything. Every time management retaliates, write it down with dates and times. Retaliation is common with whistleblowers."},
    {"side": "sent", "text": "I want my old life back. I know I can't have it. But I hope on the other side of this I'm still me."},
    {"side": "received", "text": "You did what's right and I applaud you for it. You will grow from this. Don't give up."},
    {"side": "sent", "text": "Thank you. I really needed to hear that."},
    {"side": "received", "text": "We have your back. Now go take care of yourself. And please subscribe for more stories like this."},
]

VOICE_SENT = "af_jessica"
VOICE_RECV = "af_heart"
TYPING_DUR = 1.0
GAP = 0.5

async def main():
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

asyncio.run(main())
