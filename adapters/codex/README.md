# Engineering Growth for Codex

Install all twelve skills for your user account or copy just the folders you need. Each skill works independently and follows the instructions in the active project. No project files are required for installation.

## Install from a checkout

Review the [skill folders](skills/) first. From the repository root, run one of these commands. Both examples skip existing names so you can review conflicts before updating.

### PowerShell

```powershell
$dest = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force -Path $dest | Out-Null
Get-ChildItem ./adapters/codex/skills -Directory | ForEach-Object {
    $target = Join-Path $dest $_.Name
    if (Test-Path -LiteralPath $target) { Write-Warning "Skipped $target" }
    else { Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse }
}
```

### macOS or Linux

```sh
dest="$HOME/.agents/skills"
mkdir -p "$dest"
for src in adapters/codex/skills/*; do
  target="$dest/${src##*/}"
  if [ -e "$target" ] || [ -L "$target" ]; then echo "Skipped $target"
  else cp -R "$src" "$target"; fi
done
```

Open a new Codex session in any project. Restart Codex if discovery has not refreshed. Type `$` and pick a skill. In clients showing skills under `/`, select the matching Engineering Growth entry. Built-in commands and other skills can have similar names. Use the explicit skill mention below when ambiguous.

## Try a workflow

| Skill | Example request |
|---|---|
| [Bootstrap](skills/bootstrap/SKILL.md) | `$bootstrap inspect this project and establish a lightweight engineering framework.` |
| [Brainstorm](skills/brainstorm/SKILL.md) | `$brainstorm explore the problem behind my proposed feature.` |
| [System Design](skills/system-design/SKILL.md) | `$system-design design a system for the workload I describe.` |
| [Decision](skills/decision/SKILL.md) | `$decision help me decide between the proposed alternatives.` |
| [Mentor](skills/mentor/SKILL.md) | `$mentor coach me through one unfamiliar part of this project.` |
| [Deep Dive](skills/deep-dive/SKILL.md) | `$deep-dive explain how this component works from first principles.` |
| [Experiment](skills/experiment/SKILL.md) | `$experiment design a controlled experiment for my hypothesis.` |
| [Evaluate](skills/evaluate/SKILL.md) | `$evaluate assess the current system against its acceptance criteria.` |
| [Code Review](skills/code-review/SKILL.md) | `$code-review review the current diff for concrete regressions.` |
| [Interview](skills/interview/SKILL.md) | `$interview interview me about a project decision one question at a time.` |
| [Growth Review](skills/growth-review/SKILL.md) | `$growth-review review my recent engineering growth from available evidence.` |
| [Evidence](skills/evidence/SKILL.md) | `$evidence turn this work into a defensible evidence record.` |

Illustrative sequence for a slow report — use `$brainstorm` to identify the user-visible delay, `$experiment` to compare a query change on fixed inputs, then `$evidence` to record verified results. An evaluation can measure one version without running a comparison.

## Project guidance and maintenance

For persistent project rules, merge relevant parts of the [scaffold](../../scaffold/AGENTS.md) into your project instructions, preserving local and nested rules. The [standalone bootstrap prompt](../../prompts/bootstrap.md) also works without installing skills.

Copies do not auto-update. Compare the installed folder with the new version and preserve local edits before replacing a skill. To uninstall, remove only the folders you installed from this kit. Keep private assessments and company data outside shared repositories.
