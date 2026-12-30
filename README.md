# When two shears meet

**JSP-000005 · [MathDB #315852](https://mathdb.com/p/qa0508a203c3) · Exposition · [v1.0.0](https://github.com/YuqiM/NS-CrossedShears/releases/tag/v1.0.0)**

Two waves can transport each other without generating a mixed mode. Change one wavelength and watch the pressure projection leave a measurable initial slope.

[Read the illustrated essay](Essay.pdf) · [Watch or download the 1:59 film](https://raw.githubusercontent.com/YuqiM/NS-CrossedShears/v1.0.0/Film.mp4) · [Offline lab](Lab.html) · [Lean exercises](Lesson.lean)

## Run the experiment

Download the [edition as a ZIP](https://github.com/YuqiM/NS-CrossedShears/archive/refs/tags/v1.0.0.zip), extract it and open Lab.html in a modern browser. No network connection is needed. Set the two shear frequencies. The blue wave vector is k = (a,b). Transport points along V = (b,a). Pressure removes the parallel component. The rate of the sum-frequency sine is minus one half of the orange vector. Try equal frequencies, then change just one.

The [English transcript](narration.txt) and [WebVTT captions](Film.en.vtt) accompany the narrated film. It also has visible subtitles. Publication time in UTC is recorded on the GitHub release.

## Scope and credit

The initial derivative calculation uses smooth unforced planar data on the periodic cube. See the [Clay problem statement](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf), [OpenAI’s forced construction](https://github.com/openai/NavierStokesAndEuler) and [Yao Xu’s adaptations](https://github.com/cadamcat/navier-stokes-breakdown-lean4) for the larger problem. This flow gives no singularity.

The full result is presented as an external claim. These materials seek Exposition credit only and make no claim to the original solution, a full formalization, independent validation, peer review, committee selection or an award. Further references are on page five.

**Checked here.** Lean checks the projection algebra, cancellation and size identities. The numerical lab compares a sampled derivative with the predicted coefficient for 64 pairs.

## Reproduce the checks

With elan, Git, curl, Python 3, Node.js 20+ and GNU coreutils installed, run these commands from the repository root.

```bash
sha256sum -c SHA256SUMS
lake exe cache get $(awk '/^import Mathlib[.]/{print $2}' Lesson.lean | sort -u)
bash verify.sh
```

The Lean toolchain and Mathlib revision are pinned. The verifier builds Lesson, reruns Lean with warnings as errors, compares [the axiom report](axioms.txt) for all 7 named theorems against the expected record and allows only propext, Classical.choice and Quot.sound. It then runs the calculation tests and an initial render with a mock canvas. For just the lab, run `node test.cjs`.

For optional media rebuilds use a separate copy. Run pdfLaTeX twice on [Essay.tex](Essay.tex) with Latin Modern, TikZ, fancyhdr and the indicated packages. The [renderer](make_film.py) uses Pillow, FFmpeg, DM Sans, Fraunces and DejaVu Sans. Set FONT_ROOT to the parent of the font directories shown in the script. The default render overwrites Film.mp4 with a silent captioned cut. To include narration give it a text file with the paths of two consecutive 56-second WAVs. Voice stems are excluded. Checksums identify the published files.

## Authorship and reuse

Yuqi Meng initiated the project, chose the Exposition track and directed publication. ChatGPT generated the mathematical exposition, examples, Lean exercises, software, tests, diagrams and film with synthetic narration. The verification described here is internal.

Code is distributed under [Apache 2.0](LICENSE). Original explanatory text, figures and film are offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent rights apply. Third-party work retains its own terms.

