"""Generate a photo background (no text) with Gemini. Key is read from ~/.config/femnco/gemini_key or GEMINI_API_KEY; never stored in the repo."""
import base64, json, os, pathlib, sys, urllib.request
KEY = os.environ.get('GEMINI_API_KEY') or (pathlib.Path.home() / '.config/femnco/gemini_key').read_text().strip()
MODEL = os.environ.get('GEMINI_IMAGE_MODEL', 'gemini-3.1-flash-image')
STYLE = ("Photorealistic, cinematic industrial photograph inside a real steel plant. Dark, moody, navy-blue shadows with warm orange glow from molten "
         "or hot steel. Wide shot, shallow haze, sparks or steam where natural. No text, no letters, no logos, no signage, no watermarks, no recognisable faces. "
         "Keep the top third and the bottom fifth of the frame darker and calmer so text can be placed over them. Square 1:1.")

def generate(scene, out):
    body = {"contents": [{"parts": [{"text": f"{scene}. {STYLE}"}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "1:1"}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                 data=json.dumps(body).encode(), headers={"Content-Type": "application/json", "x-goog-api-key": KEY})
    with urllib.request.urlopen(req, timeout=180) as r:
        d = json.load(r)
    for part in d['candidates'][0]['content']['parts']:
        if 'inlineData' in part:
            pathlib.Path(out).write_bytes(base64.b64decode(part['inlineData']['data']))
            return out
    raise RuntimeError('No image returned: ' + json.dumps(d)[:500])

if __name__ == '__main__':
    print(generate(sys.argv[1], sys.argv[2]))
