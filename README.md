# The largest prime factor of a highly abundant number

[Read the paper](highly-abundant.pdf) · [LaTeX source](highly-abundant.tex) · [Finite verification](verify_73080.py)

A positive integer $n$ is highly abundant if its sum of divisors $\sigma(n)$ exceeds $\sigma(m)$ for every positive $m<n$. Write $P(n)$ for its largest prime factor when $n>1$.

This research draft addresses questions of [Alaoglu and Erdős (1944), pp. 464–467](https://www.renyi.hu/~p_erdos/1944-03.pdf#page=18), also discussed in [Nicolas (1988), p. 234](https://wwwhomes.uni-bielefeld.de/achim/HCN/hcnrevisited.pdf#page=11).

* Sections 1–3 give an argument for $P(n)\le (2+o(1))\log n$ and for $P(n)^2\nmid n$ for all sufficiently large highly abundant $n$. The proof leaves open whether $P(n)\sim\log n$.
* Section 4 identifies $73080$ as the first highly abundant number with no highly abundant prime multiple. The record here is for $\sigma(n)$ itself.

## Reproduction

Run the following commands from this directory with Python 3.9 or newer and a LaTeX installation.

```sh
python verify_73080.py
pdflatex -halt-on-error highly-abundant.tex
pdflatex -halt-on-error highly-abundant.tex
```

The Python check uses exact arithmetic for Section 4. It verifies the record, the threshold for large primes, the eight remaining witnesses, and a prime multiple for every earlier record. The analytic argument in Sections 1–3 is a written proof draft and has not been formally verified.
