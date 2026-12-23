"""Thêm một bài học mới cho Sakura IELTS (luôn đọc bằng giọng số 1 = vai "buttery", nữ Mỹ af_heart, giống các bài cũ): bài vào feed.json, từ mới vào vocab.json, giọng đọc Kokoro (MP3) + audio/index.json.

Cách chạy:  python -I tools/add_lesson.py . tools/lessons/YYYY-MM-DD.json THƯ_MỤC_MÔ_HÌNH
Cần: pip install kokoro-onnx soundfile, ffmpeg, và hai file kokoro-v1.0.onnx + voices-v1.0.bin
(bản phát hành "model-files-v1.0" của kokoro-onnx).
Chạy lại nhiều lần vẫn an toàn: đoạn đã thu, bài đã có, từ đã có đều được bỏ qua.
Mỗi từ mới cần 2 mẫu câu thông dụng trong trường "use" của file bài (xem usage.json).
"""
import sys, os, re, json, subprocess, tempfile
def akey(v, t):
    b = (v + '|' + re.sub(r'\s+', ' ', str(t)).strip()).encode('utf-8')
    h1, h2 = 0x811c9dc5, 0x050c5d1f
    for x in b:
        h1 = ((h1 ^ x) * 16777619) & 0xffffffff
        h2 = ((h2 ^ x) * 16777619) & 0xffffffff
    return f'{h1:08x}{h2:08x}'

import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

REPO, LESSON, MODELS = sys.argv[1:4]
L = json.load(open(LESSON, encoding='utf-8'))
A = L['article']
A['voice'] = 'buttery'   # người dùng muốn mọi bài mới dùng đúng giọng của các bài cũ (giọng số 1, nữ Mỹ af_heart)
kok = Kokoro(os.path.join(MODELS, 'kokoro-v1.0.onnx'), os.path.join(MODELS, 'voices-v1.0.bin'))
idx_path = os.path.join(REPO, 'audio', 'index.json')
idx = json.load(open(idx_path, encoding='utf-8'))

ABBR = re.compile(r'^(mr|mrs|ms|dr|st|prof|sr|jr|vs|etc|e\.g|i\.e|a\.m|p\.m|no|approx|dept|mt|ft|co|ltd)\.$', re.I)
def sentences(t):  # same split as sentences() in index.html
    w = re.sub(r'\s+', ' ', t).strip().split(' '); out, cur = [], []
    for i, x in enumerate(w):
        cur.append(x); bare = re.sub(r'["\'”’)\]]+$', '', x)
        end = re.search(r'[.!?…]$', bare) and not ABBR.match(bare) and not re.match(r'^[A-Z]\.$', bare)
        if end or i == len(w) - 1: out.append(' '.join(cur)); cur = []
    res = []
    for s in out:
        if res and len(s.split(' ')) < 3: res[-1] += ' ' + s
        else: res.append(s)
    return res

def role_voice(role): return idx['kv'].get(role, role)
LET = {'A':'ay','B':'bee','C':'see','D':'dee','E':'ee','F':'eff','G':'jee','H':'aitch','I':'eye','J':'jay','K':'kay','L':'el','M':'em','N':'en','O':'oh','P':'pee','Q':'cue','R':'are','S':'ess','T':'tee','U':'you','V':'vee','W':'double you','X':'ex','Y':'why','Z':'zed'}
def speakable(t):  # same clean-up as the original recordings
    t = re.sub(r'\b[A-Z](?:(?:, |-| )[A-Z])+\b', lambda m: re.sub(r'\b([A-Z])\b', lambda x: LET[x.group(1)], m.group(0)), t)
    return t.replace('£', '').replace('&', ' and ')
def synth(text, voice, word=False):
    # same pace as the old lessons: 0.92 for sentences, 0.9 for single words
    s, sr = kok.create(speakable(text), voice=voice, speed=0.9 if word else 0.92, lang='en-gb' if voice[0] == 'b' else 'en-us')
    return np.asarray(s, dtype=np.float32), sr

def write_mp3(samples, sr, key):
    out = os.path.join(REPO, 'audio', key + '.mp3')
    with tempfile.NamedTemporaryFile(suffix='.wav') as w:
        sf.write(w.name, samples, sr)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', w.name, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', out], check=True)
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True, check=True).stdout)
    return round(d, 2)

made = []
def clip(text, role, timings=False):
    v = role_voice(role); key = akey(v, text)
    if key in idx['f'] and os.path.exists(os.path.join(REPO, 'audio', key + '.mp3')): return key
    if timings:
        parts, rows, t = [], [], 0.0
        pars = [p for p in re.split(r'\n+', text) if p.strip()]
        for pi, par in enumerate(pars):
            ss = sentences(par)
            for j, x in enumerate(ss):
                a, sr = synth(x, v); d = len(a) / sr
                rows.append([round(t, 3), len(x.split(' ')), round(d, 3)]); parts.append(a); t += d
                gap = 0.32 if j < len(ss) - 1 else (0.6 if pi < len(pars) - 1 else 0.12)
                parts.append(np.zeros(int(sr * gap), dtype=np.float32)); t += gap
        samples = np.concatenate(parts); idx.setdefault('tm', {})[key] = rows
    else:
        samples, sr = synth(text, v, word=len(text.split()) <= 3)
    idx['f'][key] = write_mp3(samples, sr, key); made.append((key, role, text[:50]))
    return key

# audio: article (with word timings), its glossary in the same voice, vocab words + examples in the vocab voice
clip(A['text'], A['voice'], timings=True)
for g in A['gl']: clip(g[0], A['voice'])
for w in L['vocab']: clip(w[0], 'buttery'); clip(w[3], 'buttery')

# usage.json: 2 common sentence patterns for every new word, lesson field "use":
#   {"word": [["pattern", "giải thích tiếng Việt", "example sentence", "nghĩa câu ví dụ"], [...]]}
up = os.path.join(REPO, 'usage.json')
U = json.load(open(up, encoding='utf-8')) if os.path.exists(up) else {}
missing = [w[0] for w in L['vocab'] if w[0].lower() not in U and w[0].lower() not in {k.lower() for k in (L.get('use') or {})}]
if missing: print('THIẾU mẫu câu cho:', ', '.join(missing))
for w, pats in (L.get('use') or {}).items():
    if w.lower() not in U and pats: U[w.lower()] = [list(p)[:4] for p in pats]
for w in L['vocab']:
    for p in U.get(w[0].lower(), []): clip(p[2], 'buttery')
items = sorted(U.items())
utxt = '{\n' + ',\n'.join(json.dumps(k, ensure_ascii=False) + ':' + json.dumps(v, ensure_ascii=False, separators=(',', ':')) for k, v in items) + '\n}'
json.loads(utxt); open(up, 'w', encoding='utf-8').write(utxt)
json.dump(idx, open(idx_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

# feed.json: newest article first, same one-field-per-line layout as the file
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
fp = os.path.join(REPO, 'feed.json'); feed = open(fp, encoding='utf-8').read()
if A['id'] not in feed:
    head = {k: A[k] for k in ('id', 'date', 'lv', 'title', 'voice', 'bne', 'src')}
    if A.get('at'): head['at'] = A['at']   # giờ bài bắt đầu hiện trên trang, ví dụ 2026-12-24T06:00:00+07:00
    block = J(head)[:-1] + ',\n"text":' + J(A['text']) + ',\n"gl":' + J(A['gl']) + ',\n"qs":' + J(A['qs']) + '},\n'
    mark = '"news":{"articles":[\n'; assert feed.count(mark) == 1
    feed = feed.replace(mark, mark + block)
    feed = re.sub(r'"updatedAt":"[^"]*"', '"updatedAt":"' + A['date'] + '"', feed, count=1)
    json.loads(feed); open(fp, 'w', encoding='utf-8').write(feed)

# vocab.json: append the new words to the chosen topic (one topic per line in the file)
vp = os.path.join(REPO, 'vocab.json'); lines = open(vp, encoding='utf-8').read().split('\n')
allw = {w[0].lower() for ln in lines if ln.startswith('{') for w in json.loads(ln.rstrip(','))['w']}
for i, ln in enumerate(lines):
    if ln.startswith('{"t":' + J(L['vocab_topic'])):
        comma = ln.endswith(','); topic = json.loads(ln.rstrip(','))
        topic['w'] += [(w[:5] + [None, A['at']] if A.get('at') else w) for w in L['vocab'] if w[0].lower() not in allw]
        lines[i] = J(topic) + (',' if comma else '')
vtxt = '\n'.join(lines); json.loads(vtxt); open(vp, 'w', encoding='utf-8').write(vtxt)
print('new clips:', len(made)); [print(' ', m) for m in made]
