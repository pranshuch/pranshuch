# Pranshu Choubey

**I build backends from zero, then make them hold up at scale.**

Backend engineer, mostly Go, based in Bengaluru. Over eight years I've worked at every stage a company goes through:

- **Bootstrapped:** founding engineer at Vneda, which Dockabl acquired.
- **Series A:** ran the entire backend of Clink at Dockabl, which xto10x acquired.
- **Series B to unicorn:** first engineer on Zwitch, Open's API banking product, and there through Open's growth into a unicorn. Built bank integrations that moved ~$1B.
- **Global scale:** Warner Bros. Discovery. Led the EMEA and APAC launches and redesigned a 60–90 minute feed job to run in about 2 minutes.

## What I'm building now

| Project | What it is | Stack |
|---|---|---|
| **temporal-ai-agents** | A durable execution engine for long-running AI agent workflows. Retries, step leases, a reconciler and a dead-letter queue, so a run picks up where it left off after a crash. | Go, Postgres, Kafka, OpenTelemetry |
| **robinhood-agentic-bot** | A trading bot where the LLM advises and fixed risk rules decide. Paper trading by default, with position limits and a daily loss kill switch. | Python, Claude API |
| **emotional-discovery-engine** | Find movies and shows by how you want to feel, not by genre. An LLM-annotated graph of how titles feel to watch, behind a live discovery API. | Python, FastAPI, Postgres, pgvector |
| [ai-learning-platform](https://github.com/pranshuch/ai-learning-platform) | My own AI engineering curriculum and study site, from model internals to production agent systems. Each lesson maps an AI idea to a familiar distributed-systems pattern and notes where the analogy stops holding. | JavaScript, HTML |

### A closer look: designing for failure

How `temporal-ai-agents` keeps a long-running agent run going when a worker crashes mid-step.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/temporal-ai-agents-dark.svg">
  <img alt="temporal-ai-agents architecture: the API persists a run to Postgres and publishes run_created to the agent.runs topic. A dispatcher turns runs into step jobs on agent.steps. Step workers claim each step with a 30-second lease. Transient failures go to a retry topic and a relayer re-publishes them after a backoff; terminal failures go to a dead-letter topic. A reconciler scans for stale leases every 15 seconds and requeues the run." src="assets/temporal-ai-agents-light.svg">
</picture>

<!-- Link each project name once its repo is public. Add a "Writing" section once the first case study is published. -->

<!-- Add "## Elsewhere" with the LinkedIn link once the URL is known. -->
