# Exact word separation

Ibrahim Arnous · Embry-Riddle Aeronautical University

[Read the December 2026 manuscript](manuscript/main.pdf) · [LaTeX source](manuscript/main.tex) · [Earlier preprint on Zenodo](https://doi.org/10.5281/zenodo.24601703)

Can a two-state measure-once quantum finite automaton distinguish any two distinct words with certainty? The following binary words require exactly three states.

```text
u = abbabaabbababa
v = bababaabbabaab
```

Both words consist of the same two blocks in opposite orders. Theorem 1 gives a sharp minimum relative trace of 47/64 over SU(2), while exact separation requires trace zero. Three real states suffice for this pair. Appendix A establishes that 14 is the shortest possible length for a binary counterexample and lists all four unordered pairs at that length.

Proposition 6 in Section 7 proves that three complex states suffice for every pair of the form `ab m ba` and `ba m ab`, where the spaces mark concatenation and `m` is any binary word, including the empty word. Appendix B gives the proof by winding number. The general three-state question remains open.

## Reproduce the results

Run the commands from the repository root in a Python 3.13 environment.

### Exact verification for Theorem 1 and Appendix A

```bash
python -m pip install -r requirements.txt
python verify_counterexample.py
```

The [verifier](verify_counterexample.py) checks the symbolic trace identity and the attaining matrices, then uses integer arithmetic to certify the shorter pairs and classify the exceptions at length 14. Compare the output with [verification.log](verification.log), whose first three lines record the environment. The manuscript cites [v1.0 at a9fc49d](https://github.com/IARNOUS/exact-word-separation/tree/a9fc49d20b481270d7f85325a74a2f60ff8bd016) for this code.

### Numerical check of Proposition 6

```bash
python -m pip install -r proposition6/requirements.txt
cd proposition6
python check_prop6.py
```

The [script](proposition6/check_prop6.py) regenerates [witnesses.csv](proposition6/witnesses.csv). It tests the empty word, `bb`, the four middle words in Table 3, and 600 distinct random words of lengths 8 through 100 using seed 20261214. It applies the inverse letter transitions to both full inputs and checks the output overlap and normalization to a tolerance of 1e-12.

The recorded run found 207 interior zeros and 399 endpoint zeros. The largest absolute output overlap was 1.72e-15. The sampled computations illustrate the construction. The proof for arbitrary middle words is analytical.

## Build the manuscript

With a LaTeX distribution containing latexmk, pdfLaTeX, BibTeX and TikZ, run the following from the repository root.

```bash
cd manuscript
latexmk -pdf main.tex
```

## Citation and credits

I. Arnous, *A counterexample to exact word separation by two-state quantum finite automata*. [Zenodo preprint, November 2026](https://doi.org/10.5281/zenodo.24601703). For Proposition 6, cite the December revision linked above and identify the repository commit.

The search techniques grew out of a [switched linear systems project](https://www.researchgate.net/publication/418452151_Stability_and_Instability_in_Switched_Linear_Systems_How_the_Order_of_Matrix_Transformations_Affects_Dynamical_Behavior) with Nikhil Amin and Bruno Salles, mentored by Ronald Adams. Abuzer Yakaryılmaz suggested comparing the construction with the qubit encoding of Ambainis and Watrous.

The verification software is distributed under the [MIT license](LICENSE). The Elsevier CAS files carry their own LaTeX Project Public License notices.

The author used ChatGPT and Codex for mathematical exploration, verification code, and drafting and editing parts of the manuscript. The author takes responsibility for the mathematics, computations and text.
