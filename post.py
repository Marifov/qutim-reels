"""QUTIM: vaqti kelgan reelsni Instagramga joylaydi. Faqat standart Python kerak.
  python3 post.py          vaqti kelgan bitta reelsni joylash
  python3 post.py --check  token va akkauntni tekshirish, hech narsa joylamaydi"""
import os,sys,json,time
from datetime import datetime,timedelta,timezone
from urllib.request import Request,urlopen
from urllib.parse import urlencode
from urllib.error import HTTPError,URLError
API=os.getenv('IG_API','https://graph.instagram.com/v25.0'); TZ=timezone(timedelta(hours=5)); WAIT=float(os.getenv('IG_WAIT','15'))
def call(path,post=False,**kw):
    d=urlencode(kw); rq=Request(f'{API}/{path}'+('' if post else '?'+d),d.encode() if post else None,{'Authorization':'Bearer '+os.environ['IG_TOKEN'].strip()})
    try:
        with urlopen(rq,timeout=60) as r: return json.load(r)
    except HTTPError as e:
        raise RuntimeError(f'Instagram {e.code}: '+e.read().decode(errors='replace')[:600]) from None
def key(c): return ' '.join((c or '').split('\n')[0].split())
def due(posts,now,done):
    """Bugungi, vaqti o'tgan va hali akkauntda yo'q birinchi post. O'tgan kunlarniki tashlab ketiladi."""
    for p in posts:
        at=datetime.fromisoformat(f"{p['date']}T{p['time']}").replace(tzinfo=TZ)
        if p['date']==str(now.date()) and now>=at and key(p['caption']) not in done: return p
def publish(uid,p):
    repo,sha=os.environ['GITHUB_REPOSITORY'],os.environ['GITHUB_SHA']
    err=None
    for url in (f'https://cdn.jsdelivr.net/gh/{repo}@{sha}/videos/{p["id"]}.mp4',f'https://raw.githubusercontent.com/{repo}/{sha}/videos/{p["id"]}.mp4'):
        try: box=call(f'{uid}/media',True,media_type='REELS',video_url=url,caption=p['caption'],thumb_offset=p['cover'],share_to_feed='true')['id']
        except RuntimeError as e: err=e; print('Yuklash xatosi, zaxira manzil sinaladi:',e); continue
        st='IN_PROGRESS'
        for _ in range(40):
            time.sleep(WAIT); st=call(box,fields='status_code')['status_code']
            if st!='IN_PROGRESS': break
        if st=='FINISHED': return call(f'{uid}/media_publish',True,creation_id=box)['id']   # javob noaniq bo'lsa qayta yubormaymiz: keyingi ishga tushishda akkaunt tekshiriladi
        err=RuntimeError('Video holati: '+st); print(err)
    raise err
def main(now=None):
    posts=json.load(open('posts.json')); now=now or datetime.now(TZ)
    if now.date()>datetime.fromisoformat(posts[-1]['date']).date(): print('Kampaniya tugagan.'); return
    if not os.getenv('IG_TOKEN'):
        print('::warning::IG_TOKEN hali kiritilmagan, hech narsa joylanmadi.'); return
    me=call('me',fields='user_id,username'); want=os.getenv('IG_USERNAME','').strip().lstrip('@').lower()
    print('Akkaunt: @'+me['username'])
    if me['username'].lower()!=want: sys.exit(f'TO‘XTATILDI: token @{me["username"]} niki, IG_USERNAME esa "{want}".')
    uid=me.get('user_id') or me['id']
    done={key(m.get('caption')) for m in call(f'{uid}/media',fields='caption,timestamp',limit=50)['data']}
    print('Joylangan:',sum(key(p['caption']) in done for p in posts),'/',len(posts))
    if '--check' in sys.argv: print('Hammasi tayyor.'); return
    p=due(posts,now,done)
    if not p: print('Hozir navbatda post yo‘q.'); return
    print('Joylanmoqda:',p['id']); print('Tayyor, media id:',publish(uid,p))
if __name__=='__main__': main()
