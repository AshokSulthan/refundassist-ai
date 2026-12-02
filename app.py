"""Local-only HTTP application. No customer data persistence or automatic sending."""
from urllib.parse import urlsplit
import json
import os
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from engine import ROOT, POLICY, analyze
import claude

STATIC = {'/': ('index.html', 'text/html; charset=utf-8'), '/style.css': ('style.css', 'text/css; charset=utf-8'), '/app.js': ('app.js', 'text/javascript; charset=utf-8')}

class Handler(BaseHTTPRequestHandler):
    def reply(self, status, data, content_type='application/json; charset=utf-8'):
        body = data if isinstance(data, bytes) else json.dumps(data).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.send_header('X-Frame-Options', 'DENY')
        self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self'; style-src 'self'; object-src 'none'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlsplit(self.path).path

        if path in STATIC:
            file, kind = STATIC[path]
            self.reply(
                200,
                (ROOT / 'static' / file).read_bytes(),
                kind
            )
        elif path == '/api/config':
            self.reply(200, {
                'claude_enabled': claude.configured(),
                'policy': POLICY
            })
        else:
            self.reply(404, {'error': 'Not found.'})

    def do_POST(self):
        if self.path != '/api/analyze':
            return self.reply(404, {'error': 'Not found.'})
        # Reject cross-origin browser requests. Local demo is not a multi-user service.
        origin = self.headers.get('Origin')
        if origin and origin not in (f'http://127.0.0.1:{self.server.server_port}', f'http://localhost:{self.server.server_port}'):
            return self.reply(403, {'error': 'Cross-origin request rejected.'})
        if self.headers.get('Content-Type', '').split(';')[0].strip() != 'application/json':
            return self.reply(415, {'error': 'JSON required.'})
        try:
            size = int(self.headers.get('Content-Length', '0'))
            if not 0 < size <= 12000:
                return self.reply(413, {'error': 'Invalid request size.'})
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict) or set(data) != {'mode', 'ticket'}:
                raise ValueError('Expected mode and ticket.')
            start = time.perf_counter()
            if data['mode'] == 'demo': output = analyze(data['ticket'])
            elif data['mode'] == 'claude': output = claude.generate(data['ticket'])
            else: raise ValueError('Invalid mode.')
            output['latency_ms'] = round((time.perf_counter() - start) * 1000)
            self.reply(200, output)
        except (ValueError, TypeError):
            self.reply(400, {'error': 'Invalid ticket input. Check the fields.'})
        except RuntimeError as exc:
            self.reply(503, {'error': str(exc)})


def main():
    port = int(os.getenv('PORT', '8000'))
    with ThreadingHTTPServer(('127.0.0.1', port), Handler) as server:
        print(f'RefundAssist AI: http://127.0.0.1:{port} (Ctrl+C to stop)')
        try: server.serve_forever()
        except KeyboardInterrupt: pass

if __name__ == '__main__': main()
