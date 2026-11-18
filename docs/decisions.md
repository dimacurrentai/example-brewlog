# Decisions

Short, dated records, oldest first. Each says what we decided and what it costs.

## 2026-09-01 - Store brews as JSON lines in a local file

We want zero setup and a log you can read, grep and diff. SQLite was the
alternative; it adds nothing at this size and makes hand edits awkward.
One JSON object per line, append-only, standard library only.

Cost: no indexing. Fine until a log has tens of thousands of lines.

## 2026-10-06 - Drop cold_brew from BrewMethod

`cold_brew` (added 2026-09-13) steeps for 12 to 24 hours. Logged as a brew time
it wrecks the per-method and overall averages in `brewlog stats`, and a
separate untimed code path just for it is not worth it. We track cold brew
outside brewlog instead.

Cost: old `cold_brew` lines in existing logs no longer map to a method. See
the next entry.

## 2026-10-07 - Keep unknown brew methods, show them as "other"

After removing `cold_brew`, `brewlog list` crashed on the first old line.
Rule, on purpose: a log line whose method is not a current `BrewMethod` is
never rejected and never dropped. It is loaded, shown as `other`, written back
unchanged, and left out of timing averages. The log is the user's data; the
enum is only our current vocabulary.
## 2026-11-10 - Default roast is light

The default moved from `medium` to `light`. Most logged beans are light, so the
default should match the common case and save a flag on most `add` calls.
Existing lines are unaffected because the roast is always written explicitly.
## 2026-11-18 - Roast stays at three values

Priya proposed adding `medium_dark`. Rejected: every extra value is another
choice at the prompt and another bucket in `stats`, and roast names are not
standardised between roasters, so the line between the buckets would be
arbitrary. Keep N small; put the nuance in the `notes` field.
