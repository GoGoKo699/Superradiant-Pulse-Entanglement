# Why the reference width controls exact extraction

[Overview](../README.md) · [Science guide](README.md) · [Finite test](../verification/README.md)

Give each laboratory a pure local reference, initially independent of the signal and of the other reference. Write u and v for their total photon number laws. Within a number eigenspace each pure reference contributes just one vector. Coherent beams may have multiple modes, with the sum of their mean photon numbers as cost. A common unknown global phase is harmless because the signal has fixed total charge.

Allow local number-conserving dilations, definite-number ancillas, neutral registers, and classical communication. The target on success is an exact maximally entangled state of rank D in neutral registers. References may be consumed. Independent local phase averaging leaves the successful neutral output unchanged. Equivalently, both laboratories first measure their *total* numbers a and b. Conditional on these labels the unnormalized squared Schmidt weights are


```math
w_k(a,b)=p_k\,u(a-k)\,v(b-N+k),
```


with negative indices assigned mass zero. Orthogonality follows from the distinct signal counts. Any protocol exact on average has the same pure target on every successful contributing sector, by extremality. Jointly measuring signal and reference charge therefore keeps all usable coherence. Measuring signal number alone destroys it.

## The lower bound on photons

For a pure input let the Schmidt tail after r be the sum of squared Schmidt coefficients beyond the largest r. The sum of the smallest eigenvalues is concave, by its variational minimum over projections. Applied on the unchanged side of each local measurement, with zero padding, this proves average monotonicity of the tail. A successful output contributes at least $`1-r/D`$ since a pure maximally entangled factor can be tensored only with independent residual degrees of freedom on each refined pure branch.

Take any r consecutive charges containing probability at least $`1-\eta`$ in Alice's reference. They specify at most r labels k in each sector. Summing the tail bound over sectors gives


```math
P_{\rm success}(1-r/D)\le\eta .
```


The same holds for Bob. For success at least $`\delta>0`$ use $`\eta=\delta/2`$, so $`r\ge D/2`$. A reference of mean M has such a window of at most $`1+M/\eta`$ charges by Markov's inequality. For coherent light the total is Poisson, with variance M, giving at most $`2+2\sqrt{M/\eta}`$ charges by Chebyshev's inequality. Each laboratory therefore needs order D photons or more, and coherent beams need order $`D^2`$ or more. No bound on the number of temporal modes enters.

## One filter for both upper bounds

Fix $`D=\lfloor N/2\rfloor`$ and take D consecutive labels beginning at $`\lceil N/4\rceil`$. Within a sector, locally project onto these labels and attenuate each amplitude to the smallest modulus among them. This diagonal contraction succeeds with unconditional contribution $`D\min_k w_k(a,b)`$ from that sector. Within fixed local charge, an isometry transfers the orthogonal labels to neutral registers with the same residual vector, and known phases can be removed.

* For shaped references take equal amplitudes on numbers 0 through 2N. Every $`a,b\in[N,2N]`$ admits all selected labels and each reference mass equals $`1/(2N+1)`$.
* For coherent references of mean $`N^2`$ take $`a,b\in[N^2,N^2+N]`$. The needed integers are within N of the mean, so Stirling's formula bounds every reference mass below by a positive constant times $`1/N`$.

In either case order $`N^2`$ sectors each contribute at least a constant times $`1/N^2`$. This proves the claimed orders at a fixed positive success probability. The same argument works for any fixed dimension fraction strictly between zero and one by adjusting the interior interval. The constants need not be optimal. Loss, a random relative phase, or a passive-only receiver would require different arguments.

[Sources and comparisons](../references/README.md)
