"""Security regression tests for Tagentic workspace and tool boundaries."""

from pathlib import Path

import pytest

from terai_router.tagentic.tools import Toolbox
from terai_router.tagentic.workspace import SandboxError, Workspace


def test_workspace_rejects_symlink_to_file_outside_root(tmp_path):
    root = tmp_path / "workspace"
    root.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("outside secret", encoding="utf-8")
    link = root / "outside-link.txt"
    try:
        link.symlink_to(outside)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"symlinks are unavailable: {exc}")

    with pytest.raises(SandboxError):
        Workspace(root).resolve("outside-link.txt")


def test_workspace_rejects_symlinked_directory_escape(tmp_path):
    root = tmp_path / "workspace"
    root.mkdir()
    outside = tmp_path / "outside"
    outside.mkdir()
    (outside / "secret.txt").write_text("outside secret", encoding="utf-8")
    link = root / "external"
    try:
        link.symlink_to(outside, target_is_directory=True)
    except (OSError, NotImplementedError) as exc:
        pytest.skip(f"symlinks are unavailable: {exc}")

    with pytest.raises(SandboxError):
        Workspace(root).resolve("external/secret.txt")


@pytest.mark.parametrize(
    ("tool", "args", "created_name"),
    [
        ("run_python", {"code": "from pathlib import Path; Path('python-ran.txt').write_text('ran')"},
         "python-ran.txt"),
        ("run_shell", {"command": "python -c \"from pathlib import Path; Path('shell-ran.txt').write_text('ran')\""},
         "shell-ran.txt"),
    ],
)
def test_code_and_shell_execution_require_explicit_approval(tmp_path, tool, args, created_name):
    root = tmp_path / "workspace"
    root.mkdir()
    asked = []
    box = Toolbox(Workspace(root), confirm=lambda name, summary: asked.append(name) or False)

    result = box.call(tool, args)

    assert not result.ok
    assert asked == [tool]
    assert not (root / created_name).exists()


@pytest.mark.parametrize(
    ("tool", "args"),
    [
        ("read_file", {"path": "private.txt"}),
        ("write_file", {"path": "private.txt", "content": "blocked"}),
        ("run_python", {"code": "raise SystemExit(0)"}),
        ("run_shell", {"command": "exit 0"}),
        ("remember", {"fact": "blocked"}),
    ],
)
def test_public_toolbox_blocks_private_tools_even_when_allow_is_true(tmp_path, tool, args):
    root = tmp_path / "workspace"
    root.mkdir()
    box = Toolbox(Workspace(root), public=True, yes=True)

    result = box.call(tool, args, allow=True)

    assert not result.ok
    assert "off in this public chat" in result.output
    assert not (root / "private.txt").exists()
