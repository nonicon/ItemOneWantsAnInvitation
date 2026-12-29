# Item One Wants an Invitation

[![make.fun](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/nonicon/ItemOneWantsAnInvitation/rank.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/nonicon/ItemOneWantsAnInvitation/reward.svg)](https://make.fun/c/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

A tiny standard-library Python program that writes one sentence to
`entry.txt`: the excuse a set of house keys gives for locking itself
inside and leaving its owner at the door.

The keys heard the familiar leaving-the-house chant — "keys, wallet,
phone" — and stayed on the kitchen counter, because being item one on
a checklist still deserves a proper invitation to come along.

## Run

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

With no `OUTPUT_DIR` set, the program writes to `/output/entry.txt`,
as the make.fun grader expects. No third-party packages are required.

## License

MIT — see [LICENSE](LICENSE).
