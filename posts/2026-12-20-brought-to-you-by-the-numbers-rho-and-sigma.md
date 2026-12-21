---
title: "Brought to you by the numbers ρ and σ"
date: 2026-12-20
author: "Lukas Saul"
description: "The two diagonals of the regular heptagon are its golden ratios, and they lead to complex cube roots, Fibonacci-like sequences, Pisot numbers, and equal temperament."
draft: false
---

*Lukas Saul*

## Today's sponsors

Today's episode is brought to you by the number $\boldsymbol{\rho}$, which equals $1.801937736\ldots$, and by the number $\boldsymbol{\sigma}$, which equals $2.246979604\ldots$.

You have met their cousin already. The golden ratio $\varphi = 1.618033989\ldots$ is how much longer a regular pentagon's diagonal is than its side. Draw a regular heptagon with side $1$ instead, and it has two kinds of diagonal: a short one of length $\rho$ and a long one of length $\sigma$. They are the heptagon's golden ratios, and they turn out to be stranger and more interesting than $\varphi$.

## The search for a nice formula

We set out looking for tidy exact values like the ones the pentagon gives:

$$
\cos\frac{\pi}{5} = \frac{1+\sqrt5}{4},\qquad \sin\frac{\pi}{5} = \frac{\sqrt{10-2\sqrt5}}{4}.
$$

For the heptagon, the best exact formula we could find has an $i$ in it:

$$
\cos\frac{\pi}{7} = \frac16\left(1 + \sqrt[3]{\tfrac72\bigl(-1+3i\sqrt3\bigr)} + \sqrt[3]{\tfrac72\bigl(-1-3i\sqrt3\bigr)}\right).
$$

The answer is a real number, but the formula has to pass through complex numbers on the way. That is no accident. $\cos(\pi/7)$ satisfies a cubic with three real roots, the classic *casus irreducibilis*, and Loewy and Isaacs proved that no formula built from real roots of real numbers can express it.

Square roots behave differently. Taking the square root of a complex number only halves its angle, and real square roots can do that. A cube root of a complex number trisects its angle, and real radicals cannot. That is why the pentagon, built from halvings, gets clean formulas, and the heptagon, which needs a trisection, does not. It is also why a compass and straightedge cannot draw a regular heptagon, while origami, which can trisect angles, can fold one.

## Meet $\rho$ and $\sigma$

The two diagonals are $\rho = 2\cos(\pi/7)$ and $\sigma = \rho^2 - 1$. The golden ratio has one rule, $\varphi^2 = 1 + \varphi$. The heptagon pair has a whole multiplication table:

$$
\rho^2 = 1+\sigma,\qquad \rho\sigma = \rho+\sigma,\qquad \sigma^2 = 1+\rho+\sigma.
$$

One consequence is $1/\rho + 1/\sigma = 1$, a heptagonal echo of $1/\varphi + 1/\varphi^2 = 1$. Each number is a root of a cubic with integer coefficients: $x^3 - x^2 - 2x + 1$ for $\rho$ and $x^3 - 2x^2 - x + 1$ for $\sigma$.

The golden ratio has a single “evil twin”, $-1/\varphi$, the other root of its equation. Here each number has two twins, and they swap among themselves in 3-cycles:

$$
\rho \to \frac1\sigma \to -\frac{\sigma}{\rho} \to \rho,\qquad \sigma \to -\frac{\rho}{\sigma} \to \frac1\rho \to \sigma.
$$

The same table shows up in physics. It is exactly the fusion rule of a family of anyons ($SU(2)_5$), just as $\varphi^2 = 1 + \varphi$ is the fusion rule of the Fibonacci anyon.

## Two Fibonacci sequences for the heptagon

Powers of $\varphi$ produce the Fibonacci numbers. Powers of $\rho$ and $\sigma$ produce two heptagonal sequences:

| Sequence | Terms | Recurrence | From |
| --- | --- | --- | --- |
| [A006053](https://oeis.org/A006053) | $0, 0, 1, 1, 3, 4, 9, 14, 28, 47, 89, 155, \ldots$ | $a_n = a_{n-1} + 2a_{n-2} - a_{n-3}$ | $\rho$ |
| [A006054](https://oeis.org/A006054) | $0, 0, 1, 2, 5, 11, 25, 56, 126, 283, 636, \ldots$ | $a_n = 2a_{n-1} + a_{n-2} - a_{n-3}$ | $\sigma$ |

Fibonacci numbers count walks on a 2-dot path with a loop at one end. A006053 counts walks on a 3-dot path with a loop at one end, and A006054 adds a second loop in the middle. Fibonacci also counts binary words with no two 1s in a row; A006053 counts binary words in which every run of 1s has odd length.

Both sequences have a Binet formula, like $F_n = (\varphi^n - \psi^n)/\sqrt5$. Where Fibonacci needs $\sqrt5$, the heptagon needs only the whole number 7:

$$
a_n = \operatorname{round}\!\left(\frac{2\rho-\sigma}{7}\,\sigma^n\right)\qquad\text{for A006054}.
$$

The golden version is $F_n = \operatorname{round}(\varphi^n/\sqrt5)$. Notice that only $\sigma$ gets a rounding formula. That is where the story ends.

## And the word of the day is Pisot

Not the alcoholic dog, the number. A Pisot number is a real algebraic integer greater than $1$ whose twins all have size less than $1$. That single condition is what makes the golden ratio behave like the golden ratio: its powers approach whole numbers, it gives Binet formulas you can round, and it supports self-similar tilings like Penrose's.

$\sigma$ is a Pisot number. Its twins are $-0.802$ and $0.555$, so its powers approach integers:

$$
\sigma^{12} = 16564.928\ldots \approx 16565.
$$

$\rho$ is not. One of its twins is $-1.247$, which lies outside the unit circle. The two numbers come from the same heptagon, satisfy the same multiplication table, and need the same complex cube roots, yet only one of them inherits the golden ratio's behavior. Writing them as cosines shows why: $\rho$ misses the window by $8.6^\circ$, while the “$+1$” in $\sigma = 1 + 2\cos(2\pi/7)$ moves the window so that both twins fit inside it.

The heptagon is also the last regular polygon with a prime number of sides that has a Pisot diagonal at all. From the 11-gon on, every diagonal ratio fails.

## A musical encore

Equal temperament runs into the same wall as the heptagon. A semitone is $2^{1/12}$, and $x^{12} - 2$ is irreducible, so the semitone has degree 12 over the rationals. Since $12 = 2^2 \cdot 3$ is not a power of 2, a compass and straightedge cannot construct it. The factor of 3 demands a cube root.

An interval of $k$ semitones is constructible exactly when $3 \mid k$:

| Semitones | Interval | Ratio | Constructible |
| --- | --- | --- | :---: |
| 3 | Minor third | $2^{1/4}$ | yes |
| 6 | Tritone | $\sqrt2$ | yes |
| 9 | Major sixth | $2^{3/4}$ | yes |
| 12 | Octave | $2$ | yes |
| 4 | Major third | $\sqrt[3]{2}$ | no |
| 7 | Perfect fifth | $2^{7/12}$ | no |
| 1, 2, 5, 8, 10, 11 | All others | $2^{k/12}$ | no |

The only constructible notes form the **diminished seventh chord**, $\{0, 3, 6, 9\}$, which splits the octave into four equal parts by pure halving. Its “seventh” is a decoy: it counts letter names, not sevenfold symmetry. The real 7 in music is the perfect fifth, 7 semitones wide, and it is not constructible. The equal-tempered major third is $\sqrt[3]{2}$ exactly, the classical problem of doubling the cube.

Renaissance theorists met this obstruction directly. Zarlino and others used a mesolabe, an ancient device for finding mean proportionals, to compute equal-tempered frets. It extracts cube roots mechanically, the same extra power that origami and the marked ruler have. Every equal-tempered interval can be built that way.

Why 12 notes at all? Twelve fifths almost equal seven octaves, because $7/12$ approximates $\log_2(3/2) = 0.58496\ldots$. The continued fraction of that number gives the best tunings:

$$
\tfrac12,\ \tfrac35,\ \tfrac{7}{12},\ \tfrac{24}{41},\ \tfrac{31}{53},\ \ldots
$$

These are the 5-note pentatonic scale, our 12, and the 41- and 53-note systems. The circle of fifths never closes exactly, since no power of 3 equals a power of 2; the leftover at 12 is the Pythagorean comma. This is rational approximation, not a Pisot effect. A Pisot number's powers get closer to whole numbers every time, while multiples of $\log_2(3/2)$ only come close at the convergents, then drift away again.

## What we learned

- **Square roots halve angles; cube roots trisect them.** Real square roots can halve any angle, so polygons built from halvings get clean formulas. A trisection needs a complex cube root, which is why $\cos(\pi/7)$ needs an $i$.
- **Algebraic is not the same as solvable in real radicals.** $\rho$ and $\sigma$ are real roots of simple integer cubics, yet no formula in real radicals reaches them.
- **The tool decides what you can build.** A compass and straightedge give only square roots. Origami and the marked ruler add cube roots, so they can fold the heptagon.
- **The heptagon has a full golden-ratio toolkit.** It has a multiplication table, Fibonacci-like sequences, and a Binet formula with $7$ in place of $\sqrt5$.
- **Pisot is what makes a number “golden”.** $\sigma$ has it and $\rho$ does not, even though they come from the same heptagon.
- **No dice for music.** The near-miss $2^{7/12} \approx 3/2$ behind equal temperament is not a Pisot effect. It comes from continued-fraction approximations of $\log_2(3/2)$, which explain the 5-, 12- and 53-note tunings. The equal-tempered major third is $\sqrt[3]{2}$, the same cube root that defeats the compass and straightedge.

This episode was brought to you by $\rho$ and $\sigma$. See you next time.
