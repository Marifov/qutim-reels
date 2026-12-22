"""Soxta Instagram serverida butun kampaniyani sinash: python3 test_post.py"""
import json,os,sys,threading
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import parse_qs,urlparse
from datetime import datetime,timedelta
media=[];boxes={};S=dict(bad_cdn=False,lost=False,user='qutim_test')
class H(BaseHTTPRequestHandler):
    def log_message(s,*a):0
    def out(s,o,c=200): b=json.dumps(o).encode();s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_GET(s):
        u=urlparse(s.path).path
        if u=='/me': s.out(dict(user_id='1',username=S['user']))
        elif u=='/1/media': s.out(dict(data=media[::-1][:50]))
        else: s.out(dict(status_code='ERROR' if S['bad_cdn'] and 'jsdelivr' in boxes[u[1:]]['video_url'][0] else 'FINISHED'))
    def do_POST(s):
        q=parse_qs(s.rfile.read(int(s.headers['Content-Length'])).decode())
        if s.path=='/1/media': i=f'c{len(boxes)}';boxes[i]=q;s.out(dict(id=i))
        else:
            media.append(dict(caption=boxes[q['creation_id'][0]]['caption'][0]))
            s.out(dict(error='timeout'),500) if S['lost'] else s.out(dict(id='m'))
sv=HTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
os.environ.update(IG_API=f'http://127.0.0.1:{sv.server_port}',IG_TOKEN='x',IG_USERNAME='@Qutim_test',IG_WAIT='0',GITHUB_REPOSITORY='a/b',GITHUB_SHA='c')
import post; post.print=lambda *a,**k:0
def day(d,fn=lambda n:0):
    n=datetime(2026,12,d,8,3,tzinfo=post.TZ)
    while n.hour<23: 
        fn(n)
        try: post.main(n)
        except RuntimeError: pass
        n+=timedelta(minutes=15)
for d in range(21,32):
    S.update(bad_cdn=d==24,lost=d==26); a=len(media); day(d); assert len(media)-a==(3 if d==21 else 4),(d,len(media)-a)
assert len({m['caption'] for m in media})==43
post.main(datetime(2027,1,1,13,tzinfo=post.TZ)); assert len(media)==43
S['user']='shoxmarif'; media.clear()
try: post.main(datetime(2026,12,25,22,tzinfo=post.TZ)); assert 0
except SystemExit: pass
assert not media
S['user']='qutim_test'; sys.argv.append('--check'); post.main(datetime(2026,12,25,22,tzinfo=post.TZ)); assert not media
print('OK: 3 + 10 kun x 4 = 43 post, takror yo‘q, begona akkauntga joylamaydi, zaxira manzil ishlaydi')
