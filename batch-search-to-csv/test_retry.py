"""Offline check of the retry logic with a fake session (no network, no credits): python test_retry.py"""
from batch_search import search


class Resp:
    def __init__(self, status, headers=None, body=None):
        self.status_code, self.headers, self._body = status, headers or {}, body or {}

    def json(self):
        return self._body

    def raise_for_status(self):
        assert self.status_code < 400


class Fake:
    def __init__(self, *responses):
        self.responses = list(responses)

    def get(self, *a, **k):
        return self.responses.pop(0)


waits = []
ok = Resp(200, body={"organic": [{"position": 1}]})
assert search("x", "k", Fake(Resp(429, {"Retry-After": "3"}), Resp(503), ok), waits.append) == [{"position": 1}]
assert waits == [3.0, 2.0], waits  # Retry-After honoured, then exponential backoff (2**1)
print("retry logic ok:", waits)
