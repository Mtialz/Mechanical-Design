"""Local Python 3.10+ web server; no third-party packages required."""
import argparse,json,webbrowser
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from pathlib import Path
from mechanisms.base import evaluate,curve
ROOT=Path(__file__).resolve().parent
FILES={'/':('frontend/index.html','text/html; charset=utf-8'),'/app.js':('frontend/app.js','text/javascript; charset=utf-8'),'/styles.css':('frontend/styles.css','text/css; charset=utf-8'),'/university_logo.png':('assets/university_logo.png','image/png')}
class Handler(BaseHTTPRequestHandler):
 def send(self,data,kind,status=200):
  self.send_response(status); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(data))); self.end_headers(); self.wfile.write(data)
 def do_GET(self):
  if self.path not in FILES: self.send_error(404); return
  path,kind=FILES[self.path]; self.send((ROOT/path).read_bytes(),kind)
 def do_POST(self):
  try:
   n=int(self.headers.get('Content-Length','0'))
   if not 0<n<=65536: raise ValueError('Invalid request size')
   body=json.loads(self.rfile.read(n)); name=body['mechanism']; p=body['parameters']
   if self.path=='/api/solve': result=evaluate(name,p,body['input'])
   elif self.path=='/api/curve': result={'rows':curve(name,p)}
   else: self.send_error(404); return
   self.send(json.dumps(result,allow_nan=False).encode(),'application/json')
  except (ValueError,KeyError,TypeError,OverflowError) as e: self.send(str(e).encode(),'text/plain; charset=utf-8',400)
 def log_message(self,*args): pass
if __name__=='__main__':
 parser=argparse.ArgumentParser(); parser.add_argument('--port',type=int,default=8765); parser.add_argument('--no-browser',action='store_true'); args=parser.parse_args(); server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler); url=f'http://127.0.0.1:{args.port}/'; print(url,flush=True)
 if not args.no_browser: webbrowser.open(url)
 try: server.serve_forever()
 except KeyboardInterrupt: pass
 finally: server.server_close()
