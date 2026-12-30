# Indian English male voice-over (Gemini TTS). usage: python3 scripts/make_voice.py Charon public/audio/vo_charon.wav
import base64,json,os,sys,urllib.request,wave
voice,out=sys.argv[1:3];os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
t=open('script/vo.txt').read().strip()
for a,b in(("CHINAPLAS","Chinaplas"),("2027","twenty twenty-seven"),("4-star","four-star"),("13th to 16th April","thirteenth to sixteenth April"),("’","'")): t=t.replace(a,b)
p="Say in a natural Indian English accent, like an experienced Indian business travel professional talking warmly and confidently to a fellow entrepreneur, calm and reassuring, conversational, steady pace:\n\n"
b={"contents":[{"parts":[{"text":p+t}]}],"generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-tts:generateContent",data=json.dumps(b).encode(),headers={"Content-Type":"application/json","x-goog-api-key":os.environ["GEMINI_API_KEY"]})
try: d=json.load(urllib.request.urlopen(r,timeout=200))
except urllib.error.HTTPError as e: sys.exit(f"{voice} error {e.code}: {e.read().decode()[:300]}")
c=d["candidates"][0]
if "content" not in c: sys.exit(f"{voice}: no audio, {c.get('finishReason')}")
x=base64.b64decode(next(q for q in d["candidates"][0]["content"]["parts"] if "inlineData" in q)["inlineData"]["data"])
with wave.open(out,"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(x)
print(out,round(len(x)/48000,1),"s")
