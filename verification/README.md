# Reproduce the finite calculation

The calculation evolves the count probabilities by matrix exponentiation, then sums only the sectors in the two explicit filters at s equal to zero. The two positive probabilities are lower bounds on protocols for a single pulse. Their finite values do not prove the scaling law.

Use Python 3.11 or later with assertions enabled. Run from the root of this repository.

```bash
python3 -m pip install -r verification/requirements.txt
python3 verification/check.py
```

Expected output, allowing for rounding in final digits

```text
12 0.138803 0.08108
24 0.131809 0.074723
48 0.122879 0.068983
```

[Calculation](check.py) · [Assumptions and analytical proofs](../science/README.md)
