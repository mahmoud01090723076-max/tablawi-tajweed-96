import json,os,urllib.request
for s in range(40,57):
    p=f'/tmp/work/q{s}.json'
    if os.path.exists(p): continue
    d=json.load(urllib.request.urlopen(f'https://api.alquran.cloud/v1/surah/{s}/quran-simple-clean',timeout=30))
    json.dump([a['text'] for a in d['data']['ayahs']],open(p,'w'),ensure_ascii=False)
    print(s,len(d['data']['ayahs']))
