import io
import json
import unittest

from rotor.cli import serve_json_lines


class FakeAdapter:
    def __init__(self, results):
        self.results = list(results)

    def control(self, operation, data, *, local_console=False):
        result = self.results.pop(0)
        if isinstance(result, Exception):
            raise result
        return result


class ServeJsonLinesTest(unittest.TestCase):
    def run_lines(self, results, n):
        sink = io.StringIO()
        line = json.dumps({"operation": "status", "data": {}}) + "\n"
        serve_json_lines(FakeAdapter(results), io.StringIO(line * n), sink)
        return [json.loads(x) for x in sink.getvalue().splitlines()]

    def test_bad_replies_do_not_stop_the_loop(self):
        out = self.run_lines([{"ok": True, "data": {"az": float("nan")}},
                              ["not", "a", "mapping"],
                              RuntimeError("adapter closed"),
                              {"ok": True, "data": {"az": 1.0}}], 4)
        self.assertEqual([r["ok"] for r in out], [False, False, False, True])
        self.assertIn("adapter closed", out[2]["error"])

    def test_malformed_request(self):
        sink = io.StringIO()
        serve_json_lines(FakeAdapter([]), io.StringIO("{bad\n"), sink)
        self.assertFalse(json.loads(sink.getvalue())["ok"])


if __name__ == "__main__":
    unittest.main()
