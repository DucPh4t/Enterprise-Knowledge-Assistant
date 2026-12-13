"""Canonical Luna-only evaluator. Default mode audits captured data offline."""

import os
import sys
from pathlib import Path

os.environ["RAGAS_DO_NOT_TRACK"] = "true"
os.environ["LANGSMITH_TRACING"] = "false"
os.environ["LANGCHAIN_TRACING_V2"] = "false"
# Direct script execution prepends evaluation/; remove it so the local package
# cannot shadow the separately installed upstream ragas distribution.
_script_directory = Path(__file__).resolve().parent
sys.path[:] = [p for p in sys.path if Path(p or os.getcwd()).resolve() != _script_directory]
sys.path.insert(0, str(_script_directory.parent))
from evaluation.ragas.cli import main  # noqa: E402 - path must be fixed before upstream imports

if __name__ == "__main__":
    main()
