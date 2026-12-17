# Prime factors of highly abundant numbers

**Letian Cheng** · Research draft · 17 December 2026

[Paper (PDF)](highly-abundant.pdf) · [LaTeX source](highly-abundant.tex) · [Finite verification](verify_73080.py) · [Previous draft](https://github.com/LetianCheng-Math/highly-abundant-numbers/blob/a8ea78424444a49f1ed8c9ed00f95f83e2958e18/highly-abundant.pdf)

A positive integer $n$ is highly abundant if the sum of its divisors $\sigma(n)$ exceeds $\sigma(m)$ for every positive integer $m<n$. In 1944 [Alaoglu and Erdős, pp. 464–465](https://www.renyi.hu/~p_erdos/1944-03.pdf#page=18) asked about the size and multiplicity of the largest prime factor $P^+(n)$. [Nicolas, p. 235](https://wwwhomes.uni-bielefeld.de/achim/HCN/hcnrevisited.pdf#page=11) discussed both questions in 1988.

## Results in the draft

* As $n$ tends to infinity through highly abundant numbers, $P^+(n)\sim\log n$. For all sufficiently large such $n$, the largest prime occurs only once.
* For each fixed positive integer $k$, the largest prime $p$ with $p^k\mid n$ and the smallest prime $q$ with $q^k\nmid n$ are both asymptotic to $(k\log n)^{1/k}$. Theorem 1 gives uniform inequalities for a growing range of $k$.
* The repeated prime factors satisfy $\log(n/\operatorname{rad}(n))\sim\sqrt{2\log n}$. Corollary 8 treats higher powers.

Sections 2–4 give a direct argument for the largest prime factor. The key step is to bound the possible gain in $\sigma(n)/n$ after exchanging divisors, even if the exchange increases the integer. Sections 5–6 treat prime powers. These analytic arguments are unconditional proof drafts. They have not been formally verified or peer reviewed. The estimates give no explicit bound on the exceptions.

## A separate finite question

Section 7 identifies $73080$ as the smallest highly abundant number for which no prime multiple is highly abundant. [Noe's OEIS entry A181311](https://oeis.org/A181311) gives the earlier example $46846800$. The [Left to Solve formalization](https://github.com/lefttosolve2/open-math-agents/blob/a74e312099b0502a6ea603a88a451b3246edc546/proofs/oeis-a181311.lean) uses that example with the additional condition $P^+(n)<\log n$. The minimum over **all** highly abundant numbers has $P^+(73080)=29>\log 73080$.

Run the following with Python 3.9 or newer and a LaTeX installation.

```sh
python verify_73080.py
pdflatex -halt-on-error highly-abundant.tex
pdflatex -halt-on-error highly-abundant.tex
```

The script checks the record at $73080$, the inequality for large primes, eight explicit witnesses, and a prime multiple for each earlier record. Its scope is limited to Section 7.
