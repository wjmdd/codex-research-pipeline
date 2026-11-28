---
name: codex-research-pipeline
description: Run an evidence-based research workflow from open-problem discovery through originality screening, proof construction, Lean verification, and optional paper or GitHub packaging.
metadata:
  short-description: Discover, prove, verify, and package research
---

# Codex Research Pipeline

Use this skill when the user wants a sustained mathematical, physical, or theoretical-computer-science research workflow with a visible project state.

The workflow has six stages.

1. **Discover**. Search Google Scholar or another scholarly index, arXiv, journal pages, GitHub, and cited references. Record URLs, dates, claims, open questions, and license information. Treat search snippets as leads until the source is opened.
2. **Screen**. Deduplicate candidates and score significance, tractability, formalizability, and evidence that the central claim is unfinished. Separate established results from the proposed contribution. Do not present a conjecture as open until the primary source and recent follow-up work have been checked.
3. **Frame**. Write a precise statement, definitions, assumptions, intended novelty, counterexample search plan, and a stopping condition. Preserve a research log with failed approaches and why they failed.
4. **Solve**. Work on the smallest lemma that can change the outcome. Use symbolic computation and numerical experiments as exploratory evidence, then replace them with exact arguments where the final claim needs proof.
5. **Verify**. Create a self-contained Lean file with no `sorry`, `admit`, or user-added axioms. Run the project's declared Lean toolchain and record the exact command, exit code, theorem names, and `#print axioms` output. Distinguish verification of the algebraic core from verification of an analytic or physical interpretation.
6. **Deliver**. Let the user choose a paper draft, a GitHub-ready project, or a downloadable archive. Never publish or push externally without an explicit user request.

Keep the visual panel synchronized with the research log. Every candidate must show its evidence, current status, confidence, and blocking issue. Every completed result must link to its source code, verification record, and any numerical diagnostic.

Read [references/workflow.md](references/workflow.md) when setting up a new project or deciding whether a candidate is sufficiently original and tractable.

The standalone panel is [ui/index.html](ui/index.html). It is a local visualization of project state. It does not itself claim that a theorem is proved. The Lean command remains the source of verification truth.
