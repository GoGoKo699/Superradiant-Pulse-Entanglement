# How the burst supplies many Schmidt labels

[Overview](../README.md) · [Science guide](README.md) · [Next](references.md)

Start N identical fully inverted two-level emitters in vacuum with one Markov decay operator $`J_-`$ and no other dynamics. Set the single-emitter decay rate to one. Split the complete outgoing field at $`Nt=\ln N+s`$, with s fixed. Label the early and late systems A and B. No one counts the light during emission.

With k photons emitted the symmetric atomic state is unique. Its next jump rate in scaled time is $`\lambda_k=(k+1)(N-k)/N`$. Distinct k sectors are orthogonal in the early field. Future vacuum evolution maps each remaining atomic state to the same ground state and exactly $`N-k`$ late photons. Consequently the pure field has Schmidt form


```math
|\Psi\rangle=\sum_{k=0}^N\sqrt{p_k}
\,|e_k\rangle_A |l_{N-k}\rangle_B .
```


Here $`p_k`$ is a hypothetical count probability. The k-photon vector may occupy many temporal modes. No single-mode approximation enters.

## Counts on an interior interval

The [interior count law](https://github.com/GoGoKo699/Dicke-Counting-Entanglement/blob/911481e460136b73d469983800b5c0288f8b8806/science/result.md) gives, uniformly for $`k/N`$ in a compact subinterval of (0,1),


```math
Np_k=g_s(k/N)+o(1),\qquad
g_s(x)=\frac{e^{-s}}{(1-x)^2}
\exp\!\left[-\frac{e^{-s}x}{1-x}\right].
```


To see its origin, write the kth arrival time as a sum of independent unit exponentials scaled by reciprocal rates. For $`k/N\to x`$ the identity


```math
\lambda_j^{-1}=\frac{N}{N+1}
\left(\frac1{j+1}+\frac1{N-j}\right)
```


splits the sum into an exponential maximum in law and a term converging in mean square to $`-\ln(1-x)`$. The maximum law follows from independent spacings of ordered exponentials. Centering by $`\ln N`$ gives the Gumbel density shifted by $`\ln(x/(1-x))`$. The first two waiting times have a convolution with uniformly bounded Lipschitz density. Convolution with the remaining law preserves this bound, so the centered arrival densities converge locally uniformly by compactness and weak convergence. Convolving with the survival function $`e^{-\lambda_k u}`$ for $`u\ge0`$ multiplies the density at s by $`1/\lambda_k`$ up to $`O(\lambda_k^{-2})`$. This proves the formula along every such sequence and hence uniformly on compact intervals.

A direct consequence drives the extraction. The middle half of the labels has order N entries, each with probability at least a fixed positive constant divided by N. Keeping their superposition is essential.

[Sources and comparisons](../references/README.md)
