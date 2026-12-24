#!/usr/bin/env python3
"""Deterministic generator and validator for gemini/catalog/skills-index.json."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

import yaml

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = Path(__file__).resolve().parent / "skills-index.json"

TIER_2_DATA_UI = frozenset({"openchart", "opendata-api", "shadcn"})

MANTIS_REFERENCE_ONLY = frozenset({
    "mantis-meta-agent",
    "mantis-patch",
    "mantis-pipeline-adapter",
    "mantis-plan",
    "mantis-reflect",
    "mantis-reproduce",
    "mantis-structural-index",
    "mantis-summarize",
    "mantis-threat-model",
})

DOMAIN_BY_SKILL: dict[str, str] = {
    "apple-design": "design",
    "design-systems": "design",
    "emil-design-eng": "design",
    "epic-design": "design",
    "frontend-design": "design",
    "frontend-ui-engineering": "frontend",
    "impeccable": "design",
    "openchart": "data-viz",
    "opendata-api": "data",
    "professional-technical-operations": "governance",
    "security-audit": "security",
    "shadcn": "frontend",
    "svg-design": "design",
    "ui-ux-pro-max": "design",
    "web-design-guidelines": "frontend",
    "weth-agent-coordination": "orchestration",
    "weth-project-onboarding": "governance",
    "whmcs-development": "whmcs",
    "workspace-infrastructure": "infrastructure",
}


def extract_frontmatter(skill_file: Path) -> dict[str, Any]:
    """Extract and parse YAML frontmatter from a SKILL.md file."""
    content = skill_file.read_text(encoding="utf-8")
    lines = content.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError(f"{skill_file}: missing opening YAML frontmatter delimiter '---'")

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        raise ValueError(f"{skill_file}: missing closing YAML frontmatter delimiter '---'")

    raw_yaml = "\n".join(lines[1:end_idx])
    try:
        parsed = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        raise ValueError(f"{skill_file}: invalid YAML frontmatter: {exc}") from exc

    if not isinstance(parsed, dict):
        raise ValueError(f"{skill_file}: frontmatter must be a YAML mapping")
    return parsed


def classify_skill(rel_path: Path, name: str) -> tuple[str, str]:
    """Return (tier, domain) for a skill based on its relative path and name."""
    parts = rel_path.parts
    top_dir = parts[0]

    if top_dir == "agency-agents":
        domain = parts[1] if len(parts) > 2 else "agency"
        return "tier-2a-agency", domain
    if top_dir == "mantis":
        if name == "mantis-advise":
            tier = "tier-1"
        elif name in MANTIS_REFERENCE_ONLY:
            tier = "tier-2b-mantis-ref"
        else:
            tier = "tier-2b-mantis"
        return tier, "security"
    if top_dir == "weth_sgi_skills":
        return "weth-sgi", "weth-erp"
    if name == "professional-technical-operations":
        return "tier-0", "governance"
    if name in TIER_2_DATA_UI:
        return "tier-2", DOMAIN_BY_SKILL.get(name, "data-ui")
    return "tier-1", DOMAIN_BY_SKILL.get(name, "general")


def build_index(root: Path) -> tuple[dict[str, Any], list[str]]:
    """Scan root for SKILL.md files, validate metadata, and build index payload."""
    errors: list[str] = []
    skills: list[dict[str, str]] = []
    seen_names: dict[str, str] = {}

    skill_files = sorted(root.rglob("SKILL.md"))
    for skill_file in skill_files:
        rel_path = skill_file.relative_to(root)
        canonical_path = rel_path.as_posix()
        dir_name = skill_file.parent.name

        try:
            meta = extract_frontmatter(skill_file)
        except ValueError as exc:
            errors.append(str(exc))
            continue

        raw_name = meta.get("name")
        raw_desc = meta.get("description")

        if not isinstance(raw_name, str) or not raw_name.strip():
            errors.append(f"{canonical_path}: missing or empty 'name' in frontmatter")
            continue
        if not isinstance(raw_desc, str) or not raw_desc.strip():
            errors.append(f"{canonical_path}: missing or empty 'description' in frontmatter")
            continue

        name = raw_name.strip()
        if name != dir_name:
            errors.append(
                f"{canonical_path}: frontmatter name '{name}' does not match directory '{dir_name}'"
            )
            continue

        if name in seen_names:
            errors.append(
                f"{canonical_path}: duplicate skill name '{name}' (already defined at {seen_names[name]})"
            )
            continue
        seen_names[name] = canonical_path

        description = " ".join(raw_desc.split())
        tier, domain = classify_skill(rel_path, name)
        skills.append(
            {
                "name": name,
                "tier": tier,
                "domain": domain,
                "description": description,
                "canonical_path": canonical_path,
            }
        )

    skills.sort(key=lambda item: (item["name"], item["canonical_path"]))
    payload = {
        "version": 1,
        "total_skills": len(skills),
        "skills": skills,
    }
    return payload, errors


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate or validate gemini/catalog/skills-index.json."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="Root gemini directory containing skills (default: %(default)s)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Output JSON index path (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate skills and check that the output JSON is up to date without writing.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    root = args.root.resolve()
    output = args.output.resolve()

    if not root.is_dir():
        print(f"ERROR: root directory does not exist: {root}", file=sys.stderr)
        return 1

    payload, errors = build_index(root)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    rendered = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"

    if args.check:
        if not output.is_file():
            print(f"ERROR: index file does not exist: {output}", file=sys.stderr)
            return 1
        existing = output.read_text(encoding="utf-8")
        if existing != rendered:
            print(
                f"ERROR: index file is out of date: {output}. Run build_skills_index.py to regenerate.",
                file=sys.stderr,
            )
            return 1
        print(f"OK: {payload['total_skills']} skills validated and index is up to date ({output}).")
        return 0

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"Generated {output} with {payload['total_skills']} skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
