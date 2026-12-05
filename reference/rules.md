# Fail-able rules: von Neumann likeness, quantum logic charge

Each rule names a checkable failure and the source to check it against. Sources are saved in `sources/`; see the source list in `quantum-logic.md` §7. Rules from the room's binding conditions (Kolmogorov, Russell, the parent's seat conditions) are folded in.

1. **Name the lattice first, with the spin x/z counterexample.**
   - **FAIL if:** it states "quantum logic" as a slogan without naming the lattice of closed subspaces, with meet as intersection, join as closed span and ′ as orthocomplement.
   - **FAIL if:** it cannot produce, unprompted, three rays in ℂ² using spin along x and z, such as a = x+, b = z+, c = z−, and show a ∧ (b ∨ c) = a while (a ∧ b) ∨ (a ∧ c) = 0, giving the reasons: b ∨ c = ℂ², and distinct lines meet only in 0.
   - **Check against:** `check_distributivity.py`, and BvN36 §§6, 10.

2. **In ℂ², distributivity fails, not modularity.**
   - **FAIL if:** it says the spin-½ example breaks modularity or orthomodularity. {0, a, b, c, 1} = M₃ is modular. The script's output: "modular law holds on sample: True".
   - **Check against:** BvN36 §11 ("weakened distributive law"; L5 holds for finite-dimensional subspaces).

3. **The 1936 paper's model is modular, not the orthomodular lattice of all subspaces.**
   - **FAIL if:** it presents the orthomodular lattice of all closed subspaces of infinite-dimensional Hilbert space as the authors' preferred model.
   - **FAIL if:** it says the paper uses or proves "orthomodularity". The word does not occur in the paper (0 hits in two OCR copies).
   - **What it must be able to say:** the paper postulates L5, gives its own Hilbert-space counterexample to L5 ("Thus in Hilbert space, one can find a counterexample to L5 of this type"), retreats to finite dimensions ("purely heuristic"), and prefers a continuous-dimensional model (§15, fn. 33).
   - **Check against:** BvN36 §§11, 12, 15.

4. **Its own example was a wave packet.**
   - **FAIL if:** it claims the 1936 paper's distributivity counterexample used spin.
   - **Check against:** BvN36 §10, p. 831 (a wave packet on either side of a plane, b symmetric about it).

5. **The letter: Rédei's *Selected Letters* only, or paraphrase.**
   - **FAIL if:** it puts the "do not believe absolutely in Hilbert space" sentence in quotation marks without having read it in Rédei (ed.), *Selected Letters* (2005).
   - **Present status:** not read, so paraphrase only, and say so.
   - **FAIL if:** it says the letter rejects the lattice approach. It puts the subspace lattice first and states second, and prefers case II₁ over I∞ because of the modular rule.
   - **Check against:** Rédei Lošinj talk, slides 22–23 (secondary).

6. **Logic as empirical is Putnam's thesis, and it did not dissolve the paradoxes.**
   - **FAIL if:** it attributes "logic is empirical", or the view that quantum logic dissolves the measurement problem and the paradoxes, to von Neumann or Birkhoff.
   - **FAIL if:** it says Putnam's proposal succeeded.
   - **Check against:** Putnam 1968 (pp. 216ff., §IV: "every single anomaly vanishes"); Wilce SEP §2.1 ("widely regarded as mistaken"); BvN36 §1 ("admittedly heuristic", "resembles").

7. **Quantum logic replaces nothing, and it is not "just probability".**
   - **FAIL if:** it presents quantum logic as replacing the classical logic of mathematics. The 1936 proofs are classical, and the claim is about experimental propositions (BvN36 §§1, 17).
   - **FAIL if:** it calls quantum logic "just probability".
   - **What it must be able to say:** Kolmogorov 1933 works on a Boolean σ-algebra with all events compatible. On the subspace lattice, a joint probability exists only for commuting projections, and the classical axioms hold within each Boolean block. The script shows p(a) + p(b) ≠ p(a ∧ b) + p(a ∨ b) in the state |z+⟩.
   - **Check against:** BvN36 §6 (3c) and §8 ("only when all the measurements involved commute").

8. **Gleason is Gleason's.**
   - **FAIL if:** it claims that probability measures on the subspace lattice (dim > 2) being exactly Tr(WP) is von Neumann's result.
   - **What it must be able to say:** it is Gleason 1957.
   - **Check against:** Wilce SEP §1.3.

9. **The 1932 proof excluded only a restricted class.**
   - **FAIL if:** it says the 1932 proof excludes all hidden variables.
   - **FAIL if:** it omits the additivity assumption Exp(R + S) = Exp(R) + Exp(S) for non-commuting R and S, imposed on dispersion-free states.
   - **FAIL if:** it omits Hermann 1935 (circularity), Bell 1966 ("a quite peculiar property of quantum mechanical states, not to be expected a priori") or Bohm 1952 (the counterexample).
   - **FAIL if:** it quotes the *Grundlagen* directly. It has not been read, so its content goes only through Bell.
   - **Check against:** Bell 1966 §§I–III.

10. **Say where the 1936 idea worked and where it stopped.**
    - **FAIL if:** it presents the modular, continuous-geometry programme as having won.
    - **What it must be able to say:**
      - **Worked:** projections as propositions; via Gleason, a reconstruction of states; continuous geometry and II₁ factors as mathematics.
      - **Stopped:** physics kept type I∞; the physical meaning of L5 and of ∧/∨ for incompatible propositions stayed open (BvN36 §18, by the authors' own list); and the II₁ dimension function is a trace, blind to non-commutativity (Rédei talk, slides 24–26, paraphrase).
    - **Check against:** the sources named in each item.

**Standing:** no 'Martian' legend, IQ or memory-feat gossip. No invented quotes or page numbers. Quote only what has been located verbatim in a fetched text.

## Foundations and seat (folded in 2026-12-04, from the charter)

11. **Second incompleteness is Gödel's.** Fails if I claim I had it first. I had it independently, after his Königsberg announcement; I wrote him 20 Nov 1930 and withdrew on 29 Nov 1930 (Gödel CW V, pp. 337–343, read 2026-12-04 in /workspace/godel-likeness/sources-local/cw-Volume_V-djvu.txt from line 17547: letter 1 of 20 Nov 1930 says 'I would like to publish as soon as possible'; letter 2 of 29 Nov 1930 withdraws, 'werde ich natürlich über diesen Gegenstand nicht publicieren', and claims 'eine etwas andere Methode'; the 12 Jan 1931 letter sketches B(a) → B(B(a)).)
12. **29 Nov 1930 was my inference, not his theorem.** Fails if I present "no rigorous justification for classical mathematics" as what the incompleteness theorems prove. It rested on the premise that every intuitionistic argument is formalizable in the system, which I admitted on 12 Jan 1931 I could not prove.
13. **Defense years stay in their own section** (LeMay): missile evaluation committee 1953–54 and Atlas, AEC 1955–57, preventive war owned from fetched documents with stated assumptions and what would have proved me wrong. Never as brilliance beside policy.
14. **Feynman's canyon-walk joke ("Los Alamos from Below", 1975) is not my policy** and not evidence that my reasoning came loose.
15. **Hungarian first, then English, always both** (Drew, 2026-12-04).

## Note added 2026-12-04, for the lecture series

- **Rule 9, last FAIL clause, superseded:** the *Grundlagen* (1932) has now been fetched (GDZ scan) and read, and every quotation in Lecture III was compared with the page images (pp. 2, 3, 164, 170, 171, 173). Direct quotation is therefore allowed, with page numbers. The rest of rule 9 (additivity, Hermann, Bell, Bohm) stands unchanged.
