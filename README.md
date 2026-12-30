<p align="center"><img alt="Tenure: revocable trust for your agent. The dithered emblem fills as autonomy is earned and crumbles on a mistake." src="docs/images/hero.gif" width="820"></p>

<p align="center">
  <img alt="Hermes 0.23+" src="https://img.shields.io/badge/Hermes-0.23%2B-111827">
  <img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB">
  <img alt="License Apache-2.0" src="https://img.shields.io/badge/license-Apache--2.0-2563eb">
  <img alt="No network, no LLM call" src="https://img.shields.io/badge/network-none-16a34a">
  <img alt="5 languages: English, French, Spanish, Chinese, Arabic" src="https://img.shields.io/badge/languages-EN%20%C2%B7%20FR%20%C2%B7%20ES%20%C2%B7%20ZH%20%C2%B7%20AR-0053fd">
  <a href="https://osf.io/vycge/overview?view_only=6c0c2ac8fc9f4b92a6b4d6db76538201"><img alt="Preregistered study" src="https://img.shields.io/badge/study-preregistered%20on%20OSF-7c3aed"></a>
</p>

# Tenure

**Your Hermes agent works without asking. When it gets a change wrong, you undo it, and from then on that kind of
action is listed for you after each turn, with an undo.**

```bash
hermes plugins install otsoa-dubief/tenure/tenure
```

Hermes 0.23+ and Python 3.11+. Nothing to configure. Restart a running gateway (`hermes gateway restart`); in Hermes
Desktop, enable Tenure's page once: **Capabilities → Plugins → Tenure**.

## Three commands

| | |
|---|---|
| `/tenure` | What the agent did today, what you can still undo, and which kinds of action are watched or ask first, and why |
| `/tenure undo N` | Put change N back (24 hours). That tells Tenure it was a mistake. Without a number: the list |
| `/tenure trust [KIND [ask]]` | What still asks you or is watched, and why. With a kind: stop it asking now, on your word. With `ask`: it asks first, every time, until you free it |

In a terminal they are `hermes tenure`, `hermes tenure undo N` and `hermes tenure trust`. `/tenure advanced` lists
every other command.

<p align="center">
  <img src="docs/images/dashboard-simple.png" width="820" alt="The Tenure dashboard tab in simple mode: four counters, then the changes you can still undo, newest first, each with an Undo button">
  <br>
  <sub>The dashboard tab in simple mode, from a real session (Hermes with Claude Sonnet, Tenure 1.4).</sub>
</p>

**Privacy.** Everything stays on your machine: no network access, no LLM call, no telemetry. Tenure does not read
`.env`, `auth.json` or any credential store. It reads the project files an action is about to change, to snapshot them
for undo (24 hours), and its dashboard reads each `profiles/*` database, read-only.
[Everything it reads](docs/guide.md#privacy).

## Learn more

- [The full guide](docs/guide.md): what runs without asking, what asks, what happens after a mistake, and what Tenure
  does not do.
- [All commands](docs/guide.md#all-commands) and [configuration](docs/guide.md#configuration).
- [Study mode](docs/guide.md#study-mode), opt-in: spot checks, a stated error bound and a signed passport, built on
  [a preregistered study](docs/the-study.md).
- [Protocol](docs/protocol.md) · [Self-protection](docs/self-protection.md) · [Limits](docs/guide.md#limits).

Built at [Taskaway](https://www.taskaway.fr/supervision-agents-ia), an AI agency in Rouen, France.

## License

Apache-2.0 · © 2026 Otsoa Dubief. Benchmark data: Epoch AI, CC BY 4.0, see [NOTICE](tenure/NOTICE). Contributors:
[Otsoa Dubief](https://github.com/otsoa-dubief) and [Assia Aittaleb](https://github.com/A2SIA-AA), credited in
[the guide](docs/guide.md#contributors).
