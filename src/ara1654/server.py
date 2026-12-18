
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from .core import compute, DEMO
from .web import PAGE
PORT=16540
class H(BaseHTTPRequestHandler):
    def _send(self,code,body,ctype="application/json"):
        b=body.encode() if isinstance(body,str) else body
        self.send_response(code); self.send_header("Content-Type",ctype)
        self.send_header("Content-Length",str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path=="/": self._send(200,PAGE,"text/html; charset=utf-8")
        elif self.path=="/api/health": self._send(200,json.dumps({"ok":True,"agente":"ara1654","porta":PORT}))
        elif self.path=="/api/demo": self._send(200,json.dumps(compute(DEMO)))
        else: self._send(404,json.dumps({"error":"not found"}))
    def do_POST(self):
        if self.path!="/api/ferment": return self._send(404,json.dumps({"error":"not found"}))
        try:
            n=int(self.headers.get("Content-Length",0)); data=json.loads(self.rfile.read(n) or b"{}")
            self._send(200,json.dumps(compute(data)))
        except Exception as e: self._send(400,json.dumps({"error":str(e)}))
    def log_message(self,*args): pass
def serve():
    print(f"ARA 1654 at http://127.0.0.1:{PORT}")
    ThreadingHTTPServer(("127.0.0.1",PORT),H).serve_forever()
