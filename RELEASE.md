# Release checklist

- [ ] Confirm the production compatibility walk passed and record the checked commit.
- [ ] Check that `pydantic-ai-bead` is available on PyPI and record the release version.
- [ ] From a clean checkout on bead, run `uv sync --locked`, `uv run pytest`,
  `uv build` and `uv run twine check --strict dist/*`.
- [ ] Make `kodeine/pydantic-ai-bead` public at release time and verify that the
  README and package metadata point to it.
- [ ] The operator uses the bead team's PyPI publishing account, with permission
  to create the project for the first release or the Owner/Maintainer role on the
  existing project. Provide a PyPI API token through `UV_PUBLISH_TOKEN` and run
  `uv publish dist/*` with only this version's wheel and source distribution
  in `dist/`.
- [ ] Confirm the version appears on PyPI and install it from PyPI in a clean
  bead sandbox.
