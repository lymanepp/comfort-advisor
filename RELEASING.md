# First release

1. Confirm the distribution name `comfort-advisor` is available to your PyPI account (not verified during extraction). If unavailable, change the distribution name in `pyproject.toml`, README installation command, this guide and publishing environment URL; the Python import can stay unchanged.
2. Create an empty GitHub repository `lymanepp/comfort-advisor`. From this directory:

   ```sh
   git init -b main
   git add .
   git commit -m 'Extract standalone Comfort Advisor library'
   git remote add origin https://github.com/lymanepp/comfort-advisor.git
   git push -u origin main
   ```

3. Verify GitHub CI passes. In GitHub Settings → Environments create `pypi` (optionally restrict deployment to release tags).
4. On PyPI, configure a pending Trusted Publisher at https://pypi.org/manage/account/publishing/ using project `comfort-advisor`, owner `lymanepp`, repository `comfort-advisor`, workflow `publish.yml`, environment `pypi`. No API token is needed. If the project already belongs to you, configure publishing from its project settings instead.
5. Create a GitHub release tagged `v0.1.0` targeting main. Publishing the release triggers tests, distribution build, metadata checks and OIDC publication. Verify the release at https://pypi.org/project/comfort-advisor/ and install in a fresh virtual environment.
6. For subsequent releases update the version in `pyproject.toml`, update CHANGELOG.md, commit, push, then publish a matching release tag. PyPI versions cannot be overwritten.

The original project is AGPL-3.0-or-later; the library preserves that license. A permissively licensed consumer such as RoomMind may need a different licensing arrangement before adopting it as a dependency. Do not relicense without confirming rights to all contributions.
