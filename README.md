# Shortest forbidden words in binary two-block factors

**Zhouding Liu** · Independent researcher · 27 December 2026

[Paper](Forbidden_Words.pdf) · [LaTeX source](Forbidden_Words.tex) · [Exhaustive finite checks](check_words.py)

AI-assisted research preprint. It has not undergone independent peer review.

## De Valk's conjecture

[De Valk, Question 15 on p. 22 and item 2 on p. 155 (1994)](https://ir.cwi.nl/pub/13206/13206D.pdf) proposed that a shortest forbidden word of a stationary one-dependent binary process could only be a constant word, 101 or 010. See also [Polishchuk and Positselski, Chapter 7, §7 (2005)](https://doi.org/10.1090/ulect/037/07).

## Results

For iid uniform inputs on the three labels 1, 2, 3, output a one exactly when two adjacent labels sum to at most three. Every word of length four occurs, but **10101** is impossible.

The paper gives a complete classification for binary two-block factors, with arbitrary iid input laws. Up to complementing the bits, there are three families.

| Shortest forbidden word | Minimal dimension | Example |
|---|---:|---|
| A run of n ones | n | 11111 |
| Alternating from one to one with s ones | s | 10101 |
| Two runs of k ones separated by a single zero | k+1 | 11011 |

For the alternating family the input rule must be a threshold rule up to null sets and a partition into classes. The dimensions hold for any stationary one-dependent binary process having the indicated shortest forbidden word. The general classification and the separate palindrome question beyond two-block factors remain open in this paper.

## Verification

With Python 3 and TeX Live run

~~~sh
python3 check_words.py
pdflatex -halt-on-error Forbidden_Words.tex
pdflatex -halt-on-error Forbidden_Words.tex
~~~

The program exhausts the 66,066 binary edge tables on one through four labels by searching reachable sets, and checks 39 constructions. The measure-theoretic proof covers all input spaces.

**MSC 2020** 60G10, 60G07, 05C20, 15A03, 37A50

**Keywords** de Valk, minimal zero-cylinders, one-dependence, finite dependence, block factors, forbidden words, threshold graphs, Hilbert space representations.
