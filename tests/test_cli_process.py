import os
import json
import subprocess
import sys
from pathlib import Path


def run(cmd, cwd, env=None):
    r = subprocess.run(cmd, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"Command failed: {cmd}\nstdout:\n{r.stdout}\nstderr:\n{r.stderr}")
    return r.stdout


def test_end_to_end_cli(tmp_path):
    project_root = Path(__file__).resolve().parents[1]
    env = os.environ.copy()
    env["PM_DATA_DIR"] = str(tmp_path)
    env["PYTHONPATH"] = str(project_root)

    # add user
    run([sys.executable, "main.py", "add-user", "--name", "Carol", "--email", "c@example.com"], cwd=project_root, env=env)
    data_dir = tmp_path / "data"
    users = json.loads((data_dir / "users.json").read_text())
    assert any(u["name"] == "Carol" for u in users)

    # add project
    run([sys.executable, "main.py", "add-project", "--user", "Carol", "--title", "E2EProj"], cwd=project_root, env=env)
    projects = json.loads((data_dir / "projects.json").read_text())
    assert any(p["title"] == "E2EProj" for p in projects)

    # add task with contributor
    run([sys.executable, "main.py", "add-user", "--name", "Dana"], cwd=project_root, env=env)
    run([sys.executable, "main.py", "add-task", "--project", "E2EProj", "--title", "E2ETask", "--contributors", "Dana"], cwd=project_root, env=env)
    tasks = json.loads((data_dir / "tasks.json").read_text())
    assert any(t["title"] == "E2ETask" for t in tasks)
