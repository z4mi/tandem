<!-- managed:linked-repos -->
## Linked Repositories
- z4mi/tandem
<!-- /managed:linked-repos -->

# Tandem Engineering — Code Workflow

## Branch Strategy
- **`main`** — Production-ready code. All PRs merge here after review.
- **Feature branches** — Named `feat/<short-description>` for new features, `fix/<short-description>` for bug fixes.

## Process
1. Members create feature branches from `main`
2. Push changes and open a pull request to `main`
3. Team lead reviews and merges PRs using `gh pr merge` (squash by default)
4. CI/CD runs tests on every push and PR

## PR Requirements
- All tests must pass
- New features include tests
- No lint errors