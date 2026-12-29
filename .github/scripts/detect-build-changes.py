"""Report whether a pull request changes the archive build inputs."""

import subprocess


def main() -> int:
    """Compare the PR merge commit with its base parent."""
    result = subprocess.run(
        [
            "git",
            "diff",
            "--name-only",
            "-z",
            "--no-renames",
            "HEAD^1",
            "HEAD",
            "--",
            "content",
            "data",
            "sites",
            "sets",
            "src",
            "pyproject.toml",
            "uv.lock",
            "package.json",
            "package-lock.json",
            # Include build helpers explicitly and exclude other CI scripts.
            ".github/actions/build-site",
            ".github/actions/setup-pagefind",
            ".github/scripts/prepare-runner.sh",
            ":(glob)**/*.py",
            ":(exclude,glob).github/scripts/**/*.py",
        ],
        check=True,
        stdout=subprocess.PIPE,
    )
    inventory_inputs = {
        b"src/ormos/build.py",
        b"src/ormos/deploy.py",
        b"src/ormos/paths.py",
        b"src/ormos/search.py",
        b"src/ormos/search_order.py",
        b"src/ormos/upload_plan.py",
        b".github/actions/build-site/pages/build.mjs",
    }
    print(f"build_changed={str(bool(result.stdout)).lower()}")
    changed = any(path in inventory_inputs for path in result.stdout.split(b"\0"))
    print(f"inventory_changed={str(changed).lower()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
