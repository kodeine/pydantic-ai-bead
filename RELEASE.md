# Release checklist

- [ ] Confirm the production compatibility walk passed for the package being released.
- [ ] Confirm the release version in `pyproject.toml` matches the release tag.
      Use `v0.1.0` for version `0.1.0`.
- [ ] From a clean checkout, run `uv sync --locked`, `uv run --locked pytest`,
      `uv build`, and `uv run --locked twine check --strict dist/*`.
- [ ] The operator signs in to the PyPI account that will own
      `pydantic-ai-bead`. For the first release, add a [pending trusted
      publisher](https://pypi.org/manage/account/publishing/). For later
      releases, manage the publisher under the existing PyPI project.

  | Field | Value |
  | --- | --- |
  | PyPI project name | `pydantic-ai-bead` |
  | GitHub owner | `kodeine` |
  | Repository name | `pydantic-ai-bead` |
  | Workflow name | `release.yml` |
  | Environment name | `pypi` |

- [ ] Publish a normal GitHub release for the version tag. From a clean
      checkout of the intended commit, the command for the first release is
      `gh release create v0.1.0 --target "$(git rev-parse HEAD)" --generate-notes`.
      The release workflow builds the distributions and sends them to PyPI
      with Trusted Publishing.
- [ ] Check the result at <https://pypi.org/project/pydantic-ai-bead/> and
      install the published version with `pip install pydantic-ai-bead==0.1.0`.
