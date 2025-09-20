from __future__ import annotations
import time
from contextlib import contextmanager
from typing import Callable, Generator  # use 'collections.abc' se preferir no Py 3.11+

@contextmanager
def stopwatch() -> Generator[Callable[[], float], None, None]:
    t0 = time.perf_counter()
    try:
        yield lambda: time.perf_counter() - t0
    finally:
        pass
