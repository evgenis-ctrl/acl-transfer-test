"""Rehearsal stand-in: no ACL-only guards, the shared client directly."""
from pathlib import Path
import runpy

runpy.run_path(str(Path(__file__).with_name('task_tracker.py')), run_name='__main__')
