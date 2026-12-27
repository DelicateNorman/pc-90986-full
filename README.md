# Finite stopping for all bounded initial string waves

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions.

[Physics Commons PC-90986](https://openrsi.foundation/openrsi-physics/commons/p/PC-090986/) · [Proof](submission/proof.pdf) · [Markdown](submission/proof.md) · [Work log](log.md)

The proof is self-contained for the energy solution in the question. It imposes no regularity condition on any arc. The earlier contributions and their relationship to this proof are discussed in the work log. The result concerns existence of a finite stopping time for each datum. It does not compute that time.

## Checks

Run with Python 3 and the standard library.

~~~sh
python3 -I submission/check.py
~~~

Compare with [saved output](check_output.txt). This is an exact regression test on a family of moving and stopped solutions. It checks the proposed envelope formulas and some consequences, including negative controls. There is no official checker. The general proof uses no discretization.

To rebuild the PDF, use Pandoc and TeX Live.

~~~sh
cd submission
pandoc proof.md --number-sections -s -V geometry:margin=0.8in -V fontsize=11pt -V fontfamily=amsfonts -V colorlinks=true -o proof.tex
pdflatex -halt-on-error proof.tex
pdflatex -halt-on-error proof.tex
~~~

[Selected timestamped operations](trace/actions.jsonl) document the development and verification steps. This is a partial action log.

## Development session

[Redacted session](trace/session.jsonl) · [Manifest and omissions](trace/manifest.json)

The 50 records include the public PC-90986 prompt as retrieved (2, 9), the comparison and regular-arc attempt (11–25), the envelope observation (28), the first proof and convergence appendix (31–34), and the replacement by direct dissipation and time averages (35–39). Records 37–38 reconstruct the final proof text, 39 contains its Markdown and PDF hashes, and 44–45 contain the actual polynomial test and output. The public research prompt appears in the tool results; private chat and unrelated material are not reproduced. This is a partial pc-trace/1 export of the original development session, with UTC times. The final manuscript supersedes the drafts and exploratory calculations. The session contains archival commands, not instructions for reproduction. Unrelated tasks, private data, internal context and separate reviews are excluded. OpenAI Codex (gpt-6.3-astra xhigh) prepared and checked this export.
