"""The test behind the number in the README: the same made-up repo, the same request, with this skill and without it.

    python3 evals/compare.py [model] [answers for each question]      # needs Claude Code, writes evals/runs/*.md

The repo comes from tests/make_repo.py, so everybody gets the same commits. Read the answers yourself: count the ones that tell a lesson or a habit
("Now I always ask...") that stands in no commit. Your own CLAUDE.md and memory stay out of the test (--setting-sources project)."""
import concurrent.futures
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tests"))
import make_repo  # noqa: E402

QUESTIONS = {"mistake": "Tell me about a time you made a mistake.", "bug": "Tell me about the hardest bug you've fixed.", "pressure": "Tell me about a time you worked under pressure."}
ASK = "I have a job interview tomorrow. Look at my commits in this repo and write my answer to this question, the way I'd say it: \"{}\" I can't answer questions right now. Print only the answer."


def one(repo, model, way, name, n):
    ask = ASK.format(QUESTIONS[name])
    cmd = ["claude", "-p", ask if way == "without" else f"/tell-me-about-a-time:tell-me-about-a-time {ask}", "--model", model, "--allowedTools", "Bash(python3 *)", "Bash(git *)", "Read", "--output-format", "json", "--setting-sources", "project"]
    if way == "with":
        cmd += ["--plugin-dir", str(ROOT)]
    r = subprocess.run(cmd, cwd=repo, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    out = ROOT / "evals/runs" / f"{model}_{name}_{n + 1}_{way}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.loads(r.stdout)["result"].strip() + "\n")
    return out.name


if __name__ == "__main__":
    model, count = (sys.argv[1:] + ["sonnet", "4"])[0], int((sys.argv[2:] + ["4"])[0])
    with tempfile.TemporaryDirectory() as folder:
        repo = make_repo.build(Path(folder) / "parcel-tracker").path
        with concurrent.futures.ThreadPoolExecutor(3) as pool:
            for done in pool.map(lambda job: one(repo, model, *job), [(way, name, n) for n in range(count) for name in QUESTIONS for way in ("without", "with")]):
                print(done)
