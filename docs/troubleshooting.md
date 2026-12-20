# Troubleshooting

## A custom parser action is UNKNOWN

Use a trusted pure adapter when custom actions or converters cannot be traced safely.

## A default changed without an explicit flag

Inspect providedness and default values separately for the saved argv.

## A batch includes rejected invocations

Review rejection details per invocation. One parser SystemExit is captured as evidence.

For a reproducible issue, include the installed version, relevant options, expected behavior and a small synthetic input.
