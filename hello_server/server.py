from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGE = """<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Hello world</title>
  <style>
    body { font-family: sans-serif; text-align: center; margin-top: 40px; background: #fdf6ec; }
  </style>
</head>
<body>
  <h1>Hello world</h1>
  <svg width="300" height="300" viewBox="0 0 200 200" role="img" aria-label="Cat">
    <path d="M150 170 Q195 150 175 110" stroke="#e0913a" stroke-width="10" fill="none" stroke-linecap="round"/>
    <ellipse cx="100" cy="145" rx="55" ry="40" fill="#f4a24c"/>
    <polygon points="55,65 65,20 90,50" fill="#f4a24c"/>
    <polygon points="145,65 135,20 110,50" fill="#f4a24c"/>
    <polygon points="62,58 67,32 82,50" fill="#f7c6c7"/>
    <polygon points="138,58 133,32 118,50" fill="#f7c6c7"/>
    <circle cx="100" cy="85" r="45" fill="#f4a24c"/>
    <ellipse cx="82" cy="80" rx="7" ry="10" fill="#2d2d2d"/>
    <ellipse cx="118" cy="80" rx="7" ry="10" fill="#2d2d2d"/>
    <circle cx="84" cy="76" r="2.5" fill="#fff"/>
    <circle cx="120" cy="76" r="2.5" fill="#fff"/>
    <polygon points="95,96 105,96 100,102" fill="#e57373"/>
    <path d="M100 102 Q94 110 88 106 M100 102 Q106 110 112 106" stroke="#2d2d2d" stroke-width="2" fill="none"/>
    <g stroke="#2d2d2d" stroke-width="1.5">
      <line x1="60" y1="95" x2="85" y2="98"/><line x1="60" y1="105" x2="85" y2="102"/>
      <line x1="140" y1="95" x2="115" y2="98"/><line x1="140" y1="105" x2="115" y2="102"/>
    </g>
    <ellipse cx="80" cy="180" rx="14" ry="8" fill="#e0913a"/>
    <ellipse cx="120" cy="180" rx="14" ry="8" fill="#e0913a"/>
  </svg>
</body>
</html>
"""


class HelloHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8000), HelloHandler)
    print("Serving on http://localhost:8000")
    server.serve_forever()
