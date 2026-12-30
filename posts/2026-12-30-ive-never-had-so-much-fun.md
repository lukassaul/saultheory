---
title: "I've Never Had So Much Fun: A Computer Explains the Universe, Sort Of"
date: 2026-12-30
author: "Lukas Saul"
description: "A playful computer search for numerical formulas linking physical and mathematical constants, and what its results teach us about chance."
draft: false
---

*Lukas Saul*

The universe contains certain numbers that nobody can explain. For example, the muon, a particle whose job is to be an electron but heavier, outweighs the electron by a factor of

$$
\frac{m_\mu}{m_e} = 206.7682827(46).
$$

Why? Physicists have studied this question for decades, using equipment the size of Switzerland, and their answer, to summarize, is: “Huh.”

So we decided to help, by having a computer glue together random mathematics until something fit. I've never had so much fun.

## The method, if you can call it that

We gave the computer the integers 1 through 9 and a bag of famous constants: $\pi$, $e$, $\gamma$, $\zeta(3)$, Catalan's constant, the golden ratio, some Bessel function zeros, and the heights of two zeros of the Riemann zeta function, which were just standing around. We let it add, subtract, multiply, divide, and take powers, roots, exponentials and logarithms, up to ten symbols at a time. Then we compared the wreckage with the official measured values ([1](#ref-codata), [2](#ref-pdg)).

People have been doing this for a long time. In 1951 a man named Lenz informed the *Physical Review* that the proton-to-electron mass ratio is very nearly $6\pi^5$ ([3](#ref-lenz)). His paper is a few lines long. The modern measurement disagrees with him by about a million error bars. Haha!

## Our winner

Here it is. Please remove your hat.

$$
\boxed{\;\frac{m_\mu}{m_e} \approx \left(4 - \frac{1}{4\,\zeta(3)}\right)^{4}
  = 206.768284\;}
$$

This agrees with experiment to a quarter of an error bar. It contains nothing but $\zeta(3)$ and a suspicious number of fours. I am not making this up.

The runner-up takes the second zero of the Riemann zeta function, at height $\rho_2 = 21.0220\ldots$, and raises it to the power $e$, which is something no responsible adult would do:

$$
\frac{m_\mu}{m_e} \approx \frac{\rho_2^{\,e} - 6}{\rho_2 - 2} = 206.7682827.
$$

Why subtract 6? Haha! Nobody knows!

## Then we ran it backward

At this point a sensible person would have gone to bed. Instead we asked the opposite question: can you build the constants of *mathematics* out of the constants of *physics*? You can! Measuring masses in electrons, and with $\alpha$ the fine-structure constant,

$$
\boxed{\;\pi^3 \approx m_n^{1/3}\, m_\mu^{1/2}
  \left(\ln m_\mu - \alpha^{-1/3}\right)\;}
$$

which gives $\pi = 3.1415926(1)$. So if you ever forget $\pi$, simply weigh a neutron and a muon. I've never had so much fun.

## The part where we confess

Does any of this *mean* anything? To find out, we ran the same search on fake constants, numbers we made up. The fake constants worked great.

For the muon, we found 71 formulas within one error bar. Pure luck predicts about 81. That is correct: our search for the secret of the universe did slightly *worse* than luck. For $\pi$ we found 17 formulas, where luck predicts about 17. Haha!

This is the real lesson, and serious people have made it seriously. Amir, Lemeshko and Tokieda worked out how surprised to be by $6\pi^5$ ([4](#ref-amir)). Vanchurin searched for simple expressions for the weak coupling and the Weinberg angle ([5](#ref-vanchurin)). Odrzywolek studied when a formula for a number should be believed ([6](#ref-odrzywolek)), and Stoutemyer wrote a field guide with the excellent title “How to hunt wild constants” ([7](#ref-stoutemyer)). The short version: a measurement contains only so many digits, and if you try enough formulas, you will match all of them.

Still, our formulas make predictions. When somebody measures the muon mass ratio ten times better, most of our 71 formulas will perish. If the one with the fours survives, we will be insufferable.

Until then we claim no discovery whatsoever. We claim only that it was three in the morning, the computer had just raised a Riemann zero to the power $e$, and I've never had so much fun.

## References

1. <span id="ref-codata"></span>P. Mohr, D. Newell, B. Taylor and E. Tiesinga, “CODATA Recommended Values of the Fundamental Physical Constants: 2022,” [arXiv:2409.03787](https://arxiv.org/abs/2409.03787).
2. <span id="ref-pdg"></span>F. Takahashi *et al.* (Particle Data Group), Int. J. Mod. Phys. A **41**, 2630011 (2026), [pdg.lbl.gov/2026](https://pdg.lbl.gov/2026/).
3. <span id="ref-lenz"></span>F. Lenz, “The Ratio of Proton and Electron Masses,” Phys. Rev. **82**, 554 (1951).
4. <span id="ref-amir"></span>A. Amir, M. Lemeshko and T. Tokieda, “Surprises in numerical expressions of physical constants,” [arXiv:1603.00299](https://arxiv.org/abs/1603.00299).
5. <span id="ref-vanchurin"></span>V. Vanchurin, “Numerical search for a fundamental theory,” [arXiv:hep-th/0701147](https://arxiv.org/abs/hep-th/0701147).
6. <span id="ref-odrzywolek"></span>A. Odrzywolek, “Criteria for the numerical constant recognition,” [arXiv:2002.12690](https://arxiv.org/abs/2002.12690).
7. <span id="ref-stoutemyer"></span>D. R. Stoutemyer, “How to hunt wild constants,” [arXiv:2103.16720](https://arxiv.org/abs/2103.16720).
