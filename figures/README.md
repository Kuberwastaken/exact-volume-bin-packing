# Figure: from exact volume to the extra-bin gap

![Two-panel diagram of the slack-padding gadget and the exact relationship between matching deficit and extra bins](exact-volume-gap.svg)

- **A.** A source row of load \(1-s\) is filled by eight tokens of size \(s/8\). One of the four pairs is drawn below the source row: its two tokens appear in separate rows with the same ballast label, of size \(1-s/8\). This is a schematic of an actual proof gadget, not a numerical counterexample.
- **B.** Let \(d=m-\nu_{\leq 0}\), where \(\nu_{\leq 0}\) is the maximum number of disjoint feasible triples. After placing those triples, the remaining \(3d\) items cannot contain another feasible triple, and every pair fits. The optimal extra-bin count is therefore \(\lceil d/2\rceil\). The disproof excludes \(d\leq2\) for the constructed counterexample, so it needs at least two extra bins. Dots show the counting identity, not witnesses attaining every plotted deficit.

The SVG is generated using Python's standard library:

```sh
python3 scripts/render_figure.py
python3 scripts/render_figure.py --png  # optional; requires Inkscape and DejaVu fonts
```
