"""Offline HTTP server for the ZETCHD public frontend. Python 3.8+."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import re, mimetypes, sys, webbrowser

ROOT = Path(__file__).resolve().parent / 'public'

def detail(number):
    html = (ROOT / 'rune/1/index.html').read_text(encoding='utf-8')
    return (html.replace('Rune #0001', 'Rune #' + number.zfill(4))
            .replace(r'\"k\":\"1\"', r'\"k\":\"%s\"' % number)
            .replace(r'\"rune\",\"1\"', r'\"rune\",\"%s\"' % number)
            .replace(r'\"number\":1}', r'\"number\":%s}' % number))

class LocalSite(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path.rstrip('/')
        match = re.fullmatch(r'/rune/([0-9]{1,12})', path)
        if match:
            body = detail(str(int(match[1]))).encode()
            mime = 'text/html; charset=utf-8'
        else:
            file = (ROOT / path.lstrip('/')).resolve()
            if file.is_dir():
                file = file / 'index.html'
            if not file.is_file() or ROOT not in file.parents:
                return self.send_error(404)
            mime = {'.js':'text/javascript', '.css':'text/css', '.woff2':'font/woff2',
                    '.webp':'image/webp', '.html':'text/html; charset=utf-8'}.get(file.suffix) or mimetypes.guess_type(str(file))[0] or 'application/octet-stream'
            body = file.read_bytes()
            # Restore the two props normally supplied by the Next.js server.
            if file.name == '0xs0d9y7t17_y.js':
                hook = b'[u,v]=(0,d.useState)({...p,name:a,symbol:e.x(q)}),'
                effect = b'''_localPrefill=(0,d.useEffect)(()=>{
                    const params=new URLSearchParams(window.location.search);
                    if(params.has("name")||params.has("ticker"))
                        v(prev=>({...prev,name:(params.get("name")||"").slice(0,24),
                          symbol:e.x((params.get("ticker")||"").slice(0,10))}));
                },[]),'''
                body = body.replace(hook,hook+effect,1)
        self.send_response(200)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control','no-cache')
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(body)
    do_HEAD = do_GET

if __name__ == '__main__':
    server = ThreadingHTTPServer(('127.0.0.1', 8765), LocalSite)
    url = 'http://127.0.0.1:8765/'
    print(url, flush=True)
    if '--no-browser' not in sys.argv:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()
