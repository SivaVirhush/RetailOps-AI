# Git Configuration

## Pre-commit Checks

When committing, verify:

- [ ] No `.env` files (only `.env.example`)
- [ ] No API keys or secrets in code
- [ ] All dependencies listed in requirements.txt or package.json
- [ ] Code formatted and type-checked

## Branch Strategy

- `main`: Production-ready code (deployed to Vercel)
- `develop`: Development branch for integration testing

## Commit Messages

Follow conventional commits:

```
feat: Add new feature
fix: Fix bug
docs: Update documentation
refactor: Refactor code
test: Add tests
chore: Update dependencies
```
