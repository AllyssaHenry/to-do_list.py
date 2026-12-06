"""Serve the To-Do List browser interface and its task API."""

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlsplit

from todo_list import load_tasks, save_tasks


HOST = "127.0.0.1"
PORT = 8766
MAX_REQUEST_SIZE = 16_384
MAX_TITLE_LENGTH = 200
WEB_DIRECTORY = Path(__file__).with_name("web")
INDEX_FILE = WEB_DIRECTORY / "index.html"


class TodoRequestHandler(BaseHTTPRequestHandler):
    """Handle the browser page and task-list API requests."""

    def do_GET(self):
        route = urlsplit(self.path).path
        if route in ("/", "/index.html"):
            self._serve_index()
        elif route == "/api/tasks":
            tasks = self._load_tasks()
            if tasks is not None:
                self._send_json(200, tasks)
        else:
            self._send_json(404, {"error": "Route not found."})

    def do_POST(self):
        if urlsplit(self.path).path != "/api/tasks":
            self._send_json(404, {"error": "Route not found."})
            return

        payload = self._read_json()
        if payload is None:
            return

        title = payload.get("title")
        if not isinstance(title, str) or not title.strip():
            self._send_json(400, {"error": "Enter a task name before adding it."})
            return

        title = title.strip()
        if len(title) > MAX_TITLE_LENGTH:
            self._send_json(
                400,
                {"error": f"Task names must be {MAX_TITLE_LENGTH} characters or fewer."},
            )
            return

        tasks = self._load_tasks()
        if tasks is None:
            return

        tasks.append({"title": title, "completed": False})
        if self._save_tasks(tasks):
            self._send_json(201, tasks[-1])

    def do_PATCH(self):
        route = urlsplit(self.path).path
        task_index = self._task_index(route)
        if task_index is None:
            self._send_json(404, {"error": "Task route not found."})
            return

        payload = self._read_json()
        if payload is None:
            return

        updates = {}
        if "title" in payload:
            title = payload["title"]
            if not isinstance(title, str) or not title.strip():
                self._send_json(400, {"error": "A task name cannot be empty."})
                return
            title = title.strip()
            if len(title) > MAX_TITLE_LENGTH:
                self._send_json(
                    400,
                    {
                        "error": (
                            f"Task names must be {MAX_TITLE_LENGTH} characters or fewer."
                        )
                    },
                )
                return
            updates["title"] = title

        if "completed" in payload:
            completed = payload["completed"]
            if not isinstance(completed, bool):
                self._send_json(400, {"error": "Completion status must be true or false."})
                return
            updates["completed"] = completed

        if not updates:
            self._send_json(400, {"error": "Provide a task name or completion status."})
            return

        tasks = self._load_tasks()
        if tasks is None:
            return
        if task_index >= len(tasks):
            self._send_json(404, {"error": "That task no longer exists."})
            return

        tasks[task_index].update(updates)
        if self._save_tasks(tasks):
            self._send_json(200, tasks[task_index])

    def do_DELETE(self):
        task_index = self._task_index(urlsplit(self.path).path)
        if task_index is None:
            self._send_json(404, {"error": "Task route not found."})
            return

        tasks = self._load_tasks()
        if tasks is None:
            return
        if task_index >= len(tasks):
            self._send_json(404, {"error": "That task no longer exists."})
            return

        tasks.pop(task_index)
        if self._save_tasks(tasks):
            self._send_json(200, {"ok": True})

    def _serve_index(self):
        try:
            page = INDEX_FILE.read_bytes()
        except OSError as error:
            self._send_json(500, {"error": f"Could not read the web page: {error}"})
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(page)

    def _read_json(self):
        content_length = self.headers.get("Content-Length")
        try:
            size = int(content_length) if content_length is not None else 0
        except ValueError:
            size = 0

        if size <= 0 or size > MAX_REQUEST_SIZE:
            self._send_json(400, {"error": "Request body is missing or too large."})
            return None

        try:
            payload = json.loads(self.rfile.read(size).decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            self._send_json(400, {"error": "Request body must contain valid JSON."})
            return None

        if not isinstance(payload, dict):
            self._send_json(400, {"error": "Request body must be a JSON object."})
            return None
        return payload

    def _load_tasks(self):
        try:
            return load_tasks()
        except SystemExit as error:
            self._send_json(500, {"error": str(error)})
            return None

    def _save_tasks(self, tasks):
        try:
            save_tasks(tasks)
        except OSError as error:
            self._send_json(500, {"error": f"Could not save tasks: {error}"})
            return False
        return True

    def _send_json(self, status, data):
        response = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(response)

    @staticmethod
    def _task_index(route):
        prefix = "/api/tasks/"
        if not route.startswith(prefix):
            return None

        value = route[len(prefix):]
        if not value.isascii() or not value.isdigit():
            return None
        return int(value)


def main():
    """Start the local-only browser application."""
    if not INDEX_FILE.is_file():
        raise SystemExit(f"Web page not found: {INDEX_FILE}")

    try:
        with HTTPServer((HOST, PORT), TodoRequestHandler) as server:
            print(f"To-Do List is running at http://{HOST}:{PORT}/")
            print("Press Ctrl+C to stop the server.")
            server.serve_forever()
    except KeyboardInterrupt:
        print("\nTo-Do List server stopped.")


if __name__ == "__main__":
    main()
