# WETH's Skill Library

This directory contains a set of useful Skills for agentic development with WETH.

Skills are structured documentation that can help AI agents achieve some tasks faster
and more reliably, with less guesswork. WETH's Skill library includes skills that
help agents review code, audit it for security, and write it right in the first place.

More about the skill format: https://agentskills.io

## Installation & Discovery

In the WETH shared catalog (`<CATALOG_ROOT>/weth_sgi_skills/`), these skills are indexed in `<CATALOG_ROOT>/catalog/skills-index.json` under `tier: "weth-sgi"` and consulted **on demand** by `weth-agent-coordination` without requiring global symlinks.

If you are deploying them to a standalone/external repository outside the shared catalog, copy this directory into `.agents/skills/` or `.claude/skills/` at the project root (keeping all 5 skills together, as they cross-reference each other).

## Usage

Once installed, restart your agent session and it should be able to use the
skills on its own. If you ask it _'Please review this code'_ the agent will
read the content of the `weth-review` skill and apply its guidance.

## Language and Localization Policy (pt-BR)

In line with WETH platform governance (see `AGENTS.md` Section 8), **Brazilian Portuguese (pt-BR)** is the native descriptive language of the codebase. All agents and developers modifying code in this repository must opportunistically translate and author user-facing messages, docstrings, and comments in natural Brazilian Portuguese while strictly maintaining technical API and ORM contracts.
