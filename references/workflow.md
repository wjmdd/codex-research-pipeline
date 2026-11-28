# Research workflow reference

## Candidate record

Store each candidate with these fields.

```json
{
  "title": "Precise problem title",
  "domain": "mathematics | physics | quantum | cs",
  "question": "A falsifiable open question",
  "sources": [{"kind": "paper | repo | issue", "url": "", "claim": "", "checkedAt": ""}],
  "knownBoundary": "What has already been proved",
  "proposedContribution": "The new statement to attempt",
  "scores": {"significance": 0, "tractability": 0, "formalizability": 0, "noveltyEvidence": 0},
  "status": "discovered | screened | framed | solving | verifying | delivered",
  "blocker": ""
}
```

Use a 1–5 score. Keep `noveltyEvidence` separate from significance. A famous problem with no feasible proof route should not outrank a less famous problem with a precise, testable contribution.

## Originality gate

Before solving, answer all four questions.

- What exact statement is already in the primary source?
- Which hypotheses or parameter range remain open?
- What is the smallest new statement that would be a meaningful contribution?
- What evidence would falsify the proposed statement?

If the answer to the first two questions is unclear, keep the item in screening.

## Lean gate

The formal statement should expose the mathematical assumptions directly. Keep numerical experiments in a separate file. A successful Lean command proves the theorem encoded in the file, not the unencoded interpretation. The report must say which bridge lemmas, limits, measures, or analytic definitions are still outside the formalization.

## Delivery gate

Prepare a local archive only after the user chooses a delivery mode.

- **Paper** includes an abstract, related work, exact statement, proof, limitations, and reproducibility commands.
- **GitHub project** includes a README, license placeholder, source layout, Lean toolchain, tests, and a research log.
- **Download** includes the selected files and a manifest with checksums.
