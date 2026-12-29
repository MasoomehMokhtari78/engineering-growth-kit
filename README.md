# Engineering Growth Kit

**Build software with AI. Build engineering judgment along the way.**

Coding agents can help you ship a feature without necessarily helping you understand its design. Engineering Growth Kit is a lightweight, agent-agnostic framework that helps you use those agents as technical mentors while retaining ownership of engineering decisions.

Use it to challenge assumptions, compare alternatives, design experiments, review implementations and practice explaining your decisions.

## See the difference

Suppose you need to add search to an application.

| Implementation-only request | Engineering Growth workflow |
| --- | --- |
| "Add semantic search with BGE and a vector database." | Define the retrieval problem and compare lexical, semantic and hybrid approaches. |
| Accept the generated implementation. | Ask the agent to explain trade-offs and challenge your assumptions. |
| Check whether the feature runs. | Evaluate ranking quality and latency against a baseline before choosing an approach. |

This is an illustrative workflow, not a measured benchmark. The goal is to make the decision yourself with better evidence.

## Quick start

Choose one setup:

- **Any coding agent:** Copy the [bootstrap prompt](prompts/bootstrap.md) into your agent in your project.
- **Codex:** [Install 12 Engineering Growth skills](adapters/codex/README.md) once and use them across projects.
- **Repository-level setup:** Merge the [scaffold](scaffold/) into your repository, preserving existing instructions.

No dependencies required.

Then try this with a real feature:

> Before implementing this feature, help me identify the important engineering decisions. Compare reasonable alternatives, explain their trade-offs, and ask me to choose. Suggest a way to validate the decision before we proceed.

For routine tasks, say “Implementation mode; proceed directly.”

## What's included

- [Agent instructions](scaffold/AGENTS.md) for brainstorming, design, mentoring, implementation, review, experiments and interview practice.
- [Engineering templates](scaffold/docs/engineering/) for decisions, experiments, evaluations and evidence.
- [Examples](examples/) and [agent adapters](adapters/).
- [Competency model](docs/competency-model.md) and [evidence model](docs/evidence-model.md).

## Contribute

Try the kit on a real project and share what worked or what got in your way. Useful contributions include practical examples, improved prompts, agent adapters and documentation fixes.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before submitting a change.

## Limitations

A feature in a repository is not proof of personal mastery. This is a self-assessment aid, not a certification or substitute for human mentorship. Validate agent advice independently. Never fabricate results or disclose confidential data.

See [LICENSE](LICENSE).
