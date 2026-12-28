"""Report whether a pull request changes the archive build inputs."""

import subprocess


def main() -> int:
    """Compare the PR merge commit with its base parent."""
    result = subprocess.run(
        [
            "git",
            "diff",
            "--quiet",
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
        check=False,
    )
    if result.returncode not in (0, 1):
        return result.returncode
    print(f"build_changed={'true' if result.returncode == 1 else 'false'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
