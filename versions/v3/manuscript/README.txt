A pairing formula for glove numbers and the clean handshake conjecture of Byrne, Sherwood and Wilmarth for complete graphs
Haobo Ma and Wenlin Zhang (2026)
CC BY 4.0  https://creativecommons.org/licenses/by/4.0/

Build note.pdf with Tectonic 0.17.0 using
    tectonic note.tex
or run pdflatex note.tex twice with a current TeX Live installation.
The bibliography is in note.tex.

The three links in the formal scope paragraph give the Lean definitions,
component lemma and complete-graph theorem. The multipartite formula,
the pairing formula in Theorem 4 and Corollaries 5 and 6
have written proofs. To check the upper-bound constructions, run
    python3 check.py
with Python 3.9 or later and the standard library. Each partition with
at least two parts specifies one complete multipartite graph. The program
deletes each prescribed pair at its handshake, checks both inside sets,
updates outside sets simultaneously and counts distinct gloves.
Expected output
898 multipartite graphs of orders 2 through 16, 59237 clean handshakes, exact coverage and costs.

Run python3 pairs.py to test the three phases of Theorem 4. For each
order 2 through 7 the program takes every pair of family sizes, fixes
the vertex order and assigns each unpaired player either no neighbour
among the z players or one such neighbour. It includes every permitted
edge for that assignment. These are construction tests.

The final example uses vertices a,b,c1,c2,v,z1,z2 numbered 0 through 6.
The edge list is in example(). The program tries every permutation
and split into families for three pairs and for two pairs. Counts are
ordered, including permutations of the unpaired vertices. Conditions
1 and 2 alone permit three pairs. All three conditions together permit
at most two pairs, so Theorem 4 gives glove number five. The program
simulates the five-glove schedules for every valid two-pair choice.

Expected output
148 templates, 1892 clean handshakes
3 pairs, ordered choices before and after condition 3: 4 0
2 pairs, ordered choices before and after condition 3: 2616 2160
