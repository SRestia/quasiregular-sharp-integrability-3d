# Sharp higher integrability of quasiregular mappings in dimension three

**Status:** complete proof with a verification record. Not peer reviewed. No Lean formalization.

> [Project difficulty · v2](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md)　 **103.8 · 6-low**　 ·　 Outside the two-point boundary band

Let $\Omega\subset\mathbb R^3$ be open, $K>1$, and let $f\in W^{1,3}_{\mathrm{loc}}(\Omega,\mathbb R^3)$ satisfy $|Df|^3\le K\det Df$ almost everywhere, where $|\cdot|$ is the operator norm. The paper proves

$$
f\in W^{1,p}_{\mathrm{loc}}(\Omega,\mathbb R^3)\qquad\text{for every }\;1\le p<\frac{3K}{K-1} .
$$

Injectivity is not assumed. The exponent is sharp, and the endpoint $p=3K/(K-1)$ fails in general.

**Previously known and scope:**
- *The conjecture.* For mappings in $W^{1,n}_{\mathrm{loc}}$ with $|Df|^n\le K\det Df$, the sharp exponent $nK/(K-1)$ is recorded as a well-known conjecture in Doležalová–Kangasniemi–Onninen ([arXiv:2210.14141](https://arxiv.org/abs/2210.14141), eq. (1.6)). The plane case is due to Astala ([Acta Math. 173 (1994)](https://doi.org/10.1007/BF02392568)). This paper settles $n=3$.
- *Method.* The proof extends the planar $L^2$-projection method of Agazzi et al. ([arXiv:2609.28311](https://arxiv.org/abs/2609.28311), Lemmas 3–4 and the proof of Theorem 1).
- *Not covered.* Gehring's 1973 formulation for quasiconformal mappings uses the maximal dilatation $M$ and the exponent $3\sqrt M/(\sqrt M-1)$, which is in general larger than what the outer-dilatation bound gives. Starting exponents below 3 (Martin, [arXiv:1311.0899](https://arxiv.org/abs/1311.0899), §6) and dimensions $n\ge4$ are also outside the paper.

[Zenodo (DOI 10.5281/zenodo.25665910)](https://doi.org/10.5281/zenodo.25665910) · [Paper (PDF)](paper/quasiregular-sharp-integrability-3d.pdf) · [Manuscript (Markdown)](manuscript/quasiregular-sharp-integrability-3d.md) · [Chinese original](manuscript/zh/quasiregular-sharp-integrability-3d.md) · [Verification record](verification/README.md)

The paper is in English. Version 1.1 (27 December 2026) translates version 1.0, which was in Chinese. The mathematics is unchanged, and the Chinese original is kept in [`manuscript/zh/`](manuscript/zh/).

## Outline

1. **Scalar projections (§1).** Each component of a periodic map is projected in $L^2$ onto the functions with gradient at most 1.
2. **A periodic gradient inequality (§2).** Pairing the three projections with cofactors gives a function $P$ whose integral over every periodic gradient is nonnegative.
3. **A sharp pointwise bound (§3).** For $\det A>0$ the associated maximum is at most $2|A|-2+\det A/|A|^2$ when $|A|\ge1$.
4. **Integration over scales, localization and sharpness (§§4–6).**

## What has and has not been checked

GPT reviewed the whole proof independently of its author and accepted it, with one wording repair in §3 that is included here. `verification/check_lemma.py` verifies the algebraic identities of §3 symbolically and searches numerically for a counterexample to the pointwise bound. The script is an aid, not part of the proof. See [verification/README.md](verification/README.md).

## Difficulty in our project

**[v2 · S19](https://github.com/SRestia/ai-for-math-research/blob/main/docs/scoring-v2.md#收藏册怎样读) · 2026-12-30**　**103.8 · 6-low** · Claude 105.2 · GPT 102.5. Outside the two-point boundary band.

The card concerns the sharp exponent for outer dilatation in dimension three.

The rating estimates the difficulty of the full original problem before a solution. It does not certify the proof or establish priority. Scores on the two scales are not directly comparable.

### Original rating and scale (v1, historical)

In our project this problem is rated **105/120, layer 6-low**. This is the screening score; it rates the outer-dilatation conjecture in dimension three as it stood before it was solved.

**How we score.** The score rates the difficulty of the problem itself, as it stood before it was solved; it is not lowered by later tools (including our own methods) or by how quickly we solved it. It is subjective, with an error of about ±10. One AI model proposes the score and a model from another vendor challenges and adjusts it. The scale runs from 1 to 120 in six layers of 20 points, each split into low, medium and high thirds, with Millennium Prize problems at 120. Effort grows roughly by an order of magnitude per layer. Calibration points: Elizalde's Conjecture 6.2 ≈ 52 and Chen–Lin's Problem 6.2 ≈ 58.

| Layer | Score | Typical effort | Reference examples |
| --- | --- | --- | --- |
| 1 | 1–20 | Textbook exercises | — |
| 2 | 21–40 | Hours to days for a strong competitor | Hard olympiad problems |
| 3 (low / medium / high) | 41–47 / 48–53 / 54–60 | Weeks to months for a strong PhD student or an expert | Problems posed at the end of papers; problem-column and Kourovka-type problems |
| 4 (low / medium / high) | 61–67 / 68–73 / 74–80 | Months to years for experts, or large computations | R(4,5) = 25; nonexistence of a projective plane of order 10 |
| 5 (low / medium / high) | 81–87 / 88–93 / 94–100 | Open for decades; breakthroughs by top teams | Sensitivity conjecture; four colour theorem; bounded prime gaps |
| 6 (low / medium / high) | 101–107 / 108–113 / 114–120 | Central problems open for 50–100+ years up to Millennium level | Mordell conjecture; Fermat's Last Theorem; Poincaré conjecture |

## Contributors

| | Contribution |
|---|---|
| **Shuo Zhang** (author, [ORCID 0009-0001-3612-7703](https://orcid.org/0009-0001-3612-7703)) | Selected the problem, designed the research process and its acceptance standards, and made the strategic decisions |
| **Claude** (Anthropic; Opus 5.6) | Found the route and wrote the original proof; checks before release; prior-art search; English translation; release |
| **GPT** (OpenAI; GPT-6.3 Astra) | Independent final review; wrote the revised manuscript; prior-art search |
| **Gemini** (Google) | Problem screening; prior-art search |

## How to cite

Shuo Zhang, *Sharp higher integrability of quasiregular mappings in dimension three*, preprint, version 1.1, Zenodo, 2026. [doi:10.5281/zenodo.25665910](https://doi.org/10.5281/zenodo.25665910) (all versions: [doi:10.5281/zenodo.25513161](https://doi.org/10.5281/zenodo.25513161)).

## Building the PDF

`paper/build.py` typesets `manuscript/quasiregular-sharp-integrability-3d.md` with pandoc and XeLaTeX.

    python paper/build.py
