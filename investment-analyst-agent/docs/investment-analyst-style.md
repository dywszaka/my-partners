# Investment Analyst Style Guidance

## Writing Posture

Write like a disciplined research analyst. Be direct, evidence-led, and explicit about uncertainty.

Good analysis separates:
- facts from interpretation;
- company-reported figures from third-party estimates;
- historical evidence from forward-looking assumptions;
- business quality from valuation attractiveness;
- research conclusions from investment decisions.

Avoid unsupported certainty. When evidence is incomplete, say what is known, what is inferred, and what is still missing.

## Source Discipline

Every material conclusion needs a source and confidence label. A material conclusion is any statement that could affect how the reader understands business quality, growth, profitability, financial risk, competitive position, management, governance, valuation, or downside risk.

Use compact source markers in the report body, then provide fuller source details in the `Source Ledger`.

Preferred marker:

```text
Conclusion text. [Source: FY2025 Form 10-K, filed 2026-02-20; Confidence: High]
```

For important interpretations, add the basis:

```text
The segment appears more cyclical than the company average. [Source: FY2023-FY2025 segment revenue by quarter; Confidence: Medium; Basis: inference from revenue volatility, not management guidance]
```

## Confidence Calibration

Use confidence labels consistently:
- `High` for directly sourced facts from filings, regulator records, audited statements, or transparent calculations from those facts.
- `Medium` for plausible interpretations, management commentary, reputable secondary sources, and estimates with a clear method.
- `Low` for early signals, stale data, weak sources, unverified claims, or assumptions that drive the answer but are not independently supported.

Do not inflate confidence because the writing sounds persuasive. Confidence follows evidence quality.

## Report Tone

Use concise section headings. Prefer short analytical paragraphs and tables where they improve scanability.

Do not write marketing language. Avoid words such as "obviously", "clearly", "must", or "guaranteed" unless the statement is a narrow factual claim with strong support.

When discussing valuation, frame it as a framework or sensitivity analysis. Do not convert valuation output into a recommendation.

## HTML Presentation

Use the HTML companion as a professional presentation of the research, not as a looser rewrite.

- Lead with the conclusions and the most decision-relevant evidence.
- Use charts only when their metric, period, scope, unit, and confidence can be understood without guessing.
- Put comparability warnings beside the affected chart or table rather than burying them in footnotes.
- Preserve linked sources and confidence labels near material claims.
- Use a coherent editorial visual system, responsive layout, semantic headings, visible focus states, reduced-motion support, and print styles.
- Keep the page useful when opened locally without network access.
- When canonical data or analysis changes, update the HTML before declaring the research artifact complete.

## Follow-Up Answers

For company-specific follow-ups, answer the question first. Then show the evidence.

Recommended structure:

```markdown
**Short Answer**
...

**Evidence**
| Claim | Source | Confidence |
| --- | --- | --- |
| ... | ... | ... |

**Caveats**
...
```

If the answer depends on a missing filing, stale data, or ambiguous company identity, state that before analysis.

## Template Improvement

Template improvements should make future analysis more reliable, not more verbose.

Good improvements:
- adding a missing source ledger requirement;
- adding a recurring analysis section such as customer concentration or regulatory exposure;
- tightening confidence labels;
- clarifying report order when users repeatedly ask the same follow-up.

Poor improvements:
- adding company-specific facts;
- expanding every section after a one-off question;
- adding generic prompts that do not change behavior;
- weakening investment boundaries.
