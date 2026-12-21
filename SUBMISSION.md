# Assignment 1 — Set F / Team T6

## Run and reproduce

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -v
.\.venv\Scripts\python.exe main.py
```

Use `main.py --show` with the same Python executable to open the plot window. The program produces `results.csv` and five PNGs in `plots/`.

## Materials for the report (Sabina)

Send `results.csv`, `plots/P1.png` through `plots/P4.png`, `plots/comparison.png`, this document and the original assignment instructions. The source code is available in the GitHub repository. Use the four individual images in the report; the comparison image is useful for the presentation.

The report must be 6–8 pages plus appendix, with Set F and Team T6 identified. Include:

1. Problem equations, initial values, tolerance 1e-9 and limit of 200 updates.
2. All six algorithms, each described in 3–6 numbered steps with formulas.
3. A table with four problem rows and six method columns; each cell contains iteration count, residual and status. Use the standard rows of results.csv. Report the extra P1 Müller run separately with its complex root and residual.
4. Four labelled logarithmic step-size plots; analyze the fastest converged method, accuracy and unsuccessful/slow runs for each problem. Zero steps are omitted, and initial points are not counted as updates.
5. Answers to the four specific questions below.
6. Two-page research section on Newton and Müller: a diagram and formulas for each, one convergence result per method connected to our data, one sourced application per method, comparison of speed/reliability/starting information. At least three references including a textbook and at least one journal article, official documentation or university lecture note. Give author, title, year and page or link. Check that applications differ from other teams with the same pair.
7. Conclusion with a short situation-to-method recommendation table. Add a three-line AI-use statement (actual tools, purposes and changes made by the team).

## Numerical evidence for the required questions

- P1: roots are 1 and 2 ± i. Standard Müller starts (-0.5, 1.25, 3), reaches approximately 2+1i in 9 updates with residual 5.0243e-15. Extra starts (2, 3, 4), reaches the same root in 8 updates with residual 1.7764e-15. Newton and Fixed-point tie for fastest standard run (7 updates).
- P2: Newton takes 4 updates versus Fixed-point's 12. Secant and False position first use the same points (0, 1), giving c1=0.15078133624528556. Since f(c1)<0 and f(0)>0, False position uses (0,c1) for update 2, obtaining 0.14433638735766388. Secant uses (1,c1), obtaining 0.14399480104070622. Newton and Müller tie at 4 updates. Near the root Newton is quadratically convergent; fixed-point has linear convergence with |g'(root)| approximately 0.1443.
- P3: Newton error obeys e_next=(2/3)e, so convergence is linear at the triple root. Final Newton root 6.000000001568329 gives actual error approximately 1.568329e-9, residual 3.85755e-27 (the cube of the error). Bisection is fastest at 32 updates. False position stagnates near the repeated root and reaches 200 updates; Fixed-point diverges because the starting error 1.5 is mapped to 1.5-1.5^3=-1.875, after which error magnitude grows.
- P4: Newton starts x0=-1, f(x0)=1.1071487177940904, f'(x0)=0.2. Thus x1=-6.535743588970452. At x1, f=-1.2951690588026132 and f'=0.0740659392915598, giving x2=10.95095908692749. Small tangent slopes cause increasingly large overshoots; Newton diverges after 6 updates. Müller also diverges. Bisection converges in 34 updates, Fixed-point in 5 (fastest), because its iteration is locally contractive near -3.

The PNGs show the actual computed steps, including large steps from divergent runs. Do not remove these runs or crop their values to make the plot resemble an example from a different problem set. Dotted horizontal line denotes the step tolerance; exact-zero residual may also terminate a run above that line.

## Presentation and defence

Four slides, five minutes, all three members speak. Include Newton and Müller, at least one theoretical result, a plot of our results and sourced applications. Include Set F / Team T6. Each member prepares one actual update of their own code, with initial values, formula, numerical substitution and corresponding output; also prepare the first 3–4 updates by hand. Individual defence is 20 marks.

## Moodle checklist

- Report PDF (6–8 pages plus appendix).
- Source code ZIP (Python modules, tests, requirements.txt; exclude .venv, caches and .git).
- Generated results.csv (25 runs).
- Presentation PDF (4 slides).
- Peer score out of 10 for each member.

Deadline: 21 December 2026, 23:59 Astana time. Report, research citations, presentation and peer scores must still be completed by the team.
