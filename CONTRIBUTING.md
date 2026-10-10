# Contributing

## Commit messages

- Imperative subject, 60 characters or fewer ("Add aeropress brew method").
- The body explains why: what problem you hit, what you considered and
  rejected. The diff already shows what changed.
- One logical change per commit.

## Tests

Every change needs a test. Docs-only changes are the exception. Run
`python -m pytest` before you push.

## Review

One reviewer is enough. Open a pull request against `main`, fill in the
template, and merge once the reviewer approves. Small fixes can go straight to
`main` if you tell the others.

## Brew methods and roasts

`BrewMethod` and `Roast` are deliberately small, closed lists. Values are
written to the log as strings, so never rename one; add or remove members only
with a reason in the commit message.
## Decisions

Anything we would otherwise re-argue in six months goes in `docs/decisions.md`:
a dated entry with the context, the decision and what it costs us.
