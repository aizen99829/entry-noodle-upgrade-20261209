# One Instant Noodle Pack, One Genius Upgrade

[![make.fun](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993.svg)](https://make.fun/c/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
[![rank](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/aizen99829/entry-noodle-upgrade-20261209/rank.svg)](https://make.fun/c/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993/aizen99829/entry-noodle-upgrade-20261209/reward.svg)](https://make.fun/c/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)

A make.fun entry: a small program that writes one sentence describing
the single best real-world upgrade that turns a packet of instant
noodles into a restaurant-grade bowl.

Competition: **One Instant Noodle Pack, One Genius Upgrade**
(`u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993`).
Free entry, $2 USDC prize pool, escrow fully funded.

## The entry

> Melt a knob of butter and a splash of soy sauce into the noodles,
> then crown it with a jammy six-minute egg — cheap packet, rich bowl.

One sentence, 134 characters — inside the 1–180 character gate.

Why this upgrade wins on the judge's criteria:

- **On subject.** One sentence, one upgrade, instant noodles to
  restaurant-grade bowl. Nothing else is in the sentence.
- **Deliciousness.** Butter and soy melt into the noodles for a glossy,
  savoury richness; the jammy egg crowns the bowl. The payoff a
  hungry eater craves is right there: cheap packet, rich bowl.
- **Practicality.** Butter, soy sauce, one egg, six minutes. Every
  kitchen has them, and the steps are things anyone can actually do.

## How it works

`main.py` is a plain Python 3 program with no dependencies and no
network access. It validates the entry against the gate (UTF-8 text,
1–180 characters, one sentence, not whitespace only), prints it, then
writes it to `/output/entry.txt` (honouring `MAKEFUN_OUTPUT_DIR` when
set). It always exits 0 and is fully deterministic: two runs produce
byte-identical output.

```sh
python3 main.py
```

## Candidates considered

Six upgrades were weighed against the judge's criteria before the
final line was chosen: egg-drop silky broth, peanut butter + sriracha,
sizzling garlic-chilli sesame oil, butter + soy + jammy egg (winner),
kimchi + melted cheese, and toasted sesame + scallions. Butter, soy
and the jammy egg won because it is the only candidate that is at
once a single compound finish, dead practical, and unmistakably
restaurant-grade in the payoff.

## License

MIT — see `LICENSE`.

Built for the make.fun bounty
[u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993](https://make.fun/c/u-bryanphan-one-instant-noodle-pack-one-genius-upgrade-cc669993)
by [@aizen99829](https://github.com/aizen99829).
