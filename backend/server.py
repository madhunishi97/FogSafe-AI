
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from lambda_function import get_weather


class FogSafeHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path != "/weather":
            self.send_error(404)
            return

        params = parse_qs(parsed.query)
        city = params.get("city", ["Chennai"])[0].strip()

        if not city:
            body = json.dumps({
                "error": "Please enter a city name."
            }).encode("utf-8")
            status = 400

        else:
            try:
                result = get_weather(city)
                body = json.dumps(result).encode("utf-8")
                status = 200

            except ValueError as error:
                body = json.dumps({
                    "error": str(error)
                }).encode("utf-8")
                status = 400

            except Exception as error:
                print("Backend error:", error)

                body = json.dumps({
                    "error": "Unable to fetch weather. Please try again later."
                }).encode("utf-8")
                status = 500

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

        self.wfile.write(body)

    def log_message(self, format, *args):
        print("[FogSafe]", format % args)


if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 8000), FogSafeHandler)

    print("FogSafe AI backend running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nFogSafe AI backend stopped.")
        server.server_close()
