# GitHub workflow

- Work on a short-lived branch. Open a pull request, run the tests and request review before merging into `main`.
- Use a Git email linked to your GitHub account. A GitHub noreply address keeps your personal email private.
- Keep secrets, tokens, private configuration and customer data out of commits. If a secret leaks, revoke it immediately and notify maintainers.
- Keep local environments, caches and installed dependencies out of Git. Update `.gitignore` as needed.
- Pin CI actions to full commit SHAs. Lock dependency versions when dependencies are introduced and keep plugin versions consistent with releases.
- Add CODEOWNERS when review ownership is established. Maintainers should protect `main` with required checks and review rules.
- Mark the repository archived if it is permanently unmaintained.

Run `python3 -m unittest discover -s tests -v` before opening a pull request.

## References

- [Datree GitHub practices](https://medium.com/datreeio/top-10-github-best-practices-for-developers-d6309a613227)
- [GitHub rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
- [GitHub CODEOWNERS](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners)
