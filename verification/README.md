# Verification record

- **Authorship.** Claude (Anthropic, Opus 5.6) found the route and wrote the original proof. GPT (OpenAI, GPT-6.3 Astra) reviewed it independently and wrote the revised manuscript published here.
- **Standard.** The review used the ordinary standard for a research paper: routine omitted steps and normal citations are accepted, and only gaps that affect the conclusion block acceptance. There has been no external peer review and there is no Lean formalization.

## Review by GPT: accept

| Part | What was checked |
| --- | --- |
| §1 projection | Direction of the variational inequalities; continuity of $W^{1,2}$ inputs is enough; no measurable selection is needed. |
| §2 periodic inequality | The cofactor pairing is a sum of three mixed Jacobians, each with zero integral in $W^{1,3}$ by periodic approximation. |
| §3 pointwise bound | All eight classes of fixed rows, including repeated singular values and rows of length one; the cases with one or two fixed rows and $r>1$ are the tightest. |
| §4 integration over scales | Absolute integrability at both ends for $p>3$, and the sign of the resulting coefficient for every $p<3K/(K-1)$. |
| §§5–6 localization and endpoint | Passage to general domains, the self-improvement step, and the radial example showing that the endpoint fails. |

**Repair made.** The original text defined the fixed rows in §3 in a way that could be read as disjoint classes, on which a maximum need not be attained. The classes are now allowed to overlap. Only the upper bound is used, so the theorem did not change.

## Script

[`check_lemma.py`](check_lemma.py) (output in [`check_lemma.log`](check_lemma.log)) verifies the algebraic identities of §§3–4 symbolically. It also searches for a violation of the pointwise bound (3) over 1600 random matrices by row-by-row maximization. The smallest margin found is $-1.1\times10^{-15}$, which is rounding error. The search is a sanity check, not a proof.

## Prior art

Searches by GPT and Claude on 22 December 2026 (arXiv, GitHub, Zenodo, MathOverflow and the web) found no earlier proof in the same scope. A third search with Gemini gave the same result. Searches cannot exclude work that is unindexed or very recent.

- The conjecture for $W^{1,n}_{\mathrm{loc}}$ and the outer dilatation is [arXiv:2210.14141](https://arxiv.org/abs/2210.14141), eq. (1.6).
- The closest work is [arXiv:2609.28311](https://arxiv.org/abs/2609.28311) (Agazzi et al.), which supplies the planar projection method. No published sequel with this three-dimensional result was found.
- Gehring's 1973 formulation in terms of the maximal dilatation, and starting exponents below 3, are not settled by this paper.
