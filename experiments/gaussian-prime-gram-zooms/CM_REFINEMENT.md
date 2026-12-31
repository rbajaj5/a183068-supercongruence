# An extra block of digits for the Gaussian unit root

For a split prime $p\equiv1\pmod4$, write $p=a^2+b^2$ with $a\equiv1\pmod4$. Choose the root $i^2=-1$ in $\mathbb Z_p$ for which $bi\equiv a\pmod p$. Then $\alpha=a+bi$ is the unit root of $X^2-2aX+p$. Write

$$
q=p^r,\qquad m=(q-1)/4,\qquad M=2m,\qquad
L_r=(-4)^{-m}\binom{2m}{m},\qquad R_r=L_r/L_{r-1}
$$

for $r\ge1$, with $L_0=1$. This normalization gives $L_r=P_M(0)$ for the Legendre polynomial. Omitting the power of 2 can destroy the congruence even modulo $p$. For example, at $p=5$ the unnormalized signed value $-2$ has polynomial residual $(-2)^2-2(-2)+5=13$ for this choice of curve.

[Coster and van Hamme, *Journal of Number Theory* 38 (1991), 265–286, Example 1 on p. 267](https://ir.cwi.nl/pub/1600/1600D.pdf#page=3) give $R_r\equiv\alpha\pmod{p^{2r}}$ by taking their odd parameter to be 1. Their curve is $y^2=x(x^2-4)$. Each $L_r$ is a unit because doubling the base-$p$ digits of $m$ produces no carries.

For $d=1,2$ let $H_d(n)=\sum_{1\le j\le n,\ p\nmid j}j^{-d}$. Then

$$
\boxed{\displaystyle \frac{R_r}{\alpha}\equiv 1+\frac{q^2}{16} H_2(m)\pmod{q^3}.}
$$

This calculation gives the next $r$ digits of the relative error. We use the published result to identify the limit. No priority claim is made for the refinement.

## Proof

**Complete blocks.** Set $F(n)=\prod_{1\le j\le n,\ p\nmid j} j$. Multiplication by 2 permutes the units modulo $q$, so $H_2(q)\equiv H_2(q)/4\pmod q$. As $p\ge5$, we get $H_2(q)\equiv0\pmod q$. Pairing $j$ with $q-j$ gives $H_2(M)\equiv0\pmod q$ and

$$
H_1(q)\equiv -q H_2(M)\equiv0\pmod{q^2}.
$$

Thus every complete block shifted by a multiple of $q$ has product $F(q)$ modulo $q^3$. Indeed, in $\prod_{p\nmid j,\,1\le j\le q}(1+cq/j)$ the linear term is $cq H_1(q)$ and the quadratic term is $c^2q^2(H_1(q)^2-H_2(q))/2$. Both vanish modulo $q^3$. Splitting complete blocks from the final partial block gives, for $c\ge0$ and $0\le n<q$,

$$
\frac{F(n+cq)}{F(n)}\equiv F(q)^c U_c(n)\pmod{q^3},
\qquad U_c(n)=\prod_{1\le j\le n,\ p\nmid j}(1+cq/j).
$$

**Normalization.** Let $t=(p-1)/4$ and $D=(-4)^{\varphi(q)/4}$. Removing the multiples of $p$ from the factorials gives $R_r=D^{-1} F(M)/F(m)^2$. On the units represented by $1\le j\le M$, the map $j\mapsto\min(2j,q-2j)$ is a permutation, since it multiplies by 2 on units modulo sign. Exactly $\varphi(q)/4$ of these indices exceed $m$. Equating the products before and after this permutation gives the exact identity

$$
D^{-1}=\prod_{m<j\le M,\ p\nmid j}(1-q/(2j)).
$$

**One step.** On replacing $q$ by $pq$, the three quantities $m,M,D$ become $m+tq,M+2tq,D^p$. The complete blocks cancel, giving

$$
\frac{R_{r+1}}{R_r}\equiv D^{-4t}U_{2t}(M)U_t(m)^{-2}\pmod{q^3}.
$$

For factors $1+x$ with $x\in q\mathbb Z_p$, the truncated logarithm $x-x^2/2$ is additive on products modulo $q^3$. Write $A=H_1(M)-H_1(m)$. The two logarithms on the right are

$$
\begin{aligned}
\log(D^{-4t})&\equiv -2tqA-\tfrac t2q^2(H_2(M)-H_2(m)),\\
\log(U_{2t}(M)U_t(m)^{-2})&\equiv 2tqA-2t^2 q^2 H_2(M)+t^2q^2 H_2(m).
\end{aligned}
$$

The linear terms cancel. Since $q\mid H_2(M)$, only $t(t+1/2)q^2H_2(m)$ remains. Its square vanishes modulo $q^3$, hence

$$
\frac{R_{r+1}}{R_r}\equiv 1+\frac{p^2-1}{16}q^2H_2(m)\pmod{q^3}.
$$

**Telescoping.** For $s\ge r$, the indices $(p^s-1)/4$ and $m$ differ by a multiple of $q$. Every complete block of the reciprocal squares sums to zero modulo $q$, so their $H_2$ values agree modulo $q$. Multiply the one-step formulas for $s=r,r+1,\ldots$. The left side tends to $\alpha/R_r$. Cross terms vanish modulo $q^3$ and the linear corrections sum to

$$
\frac{p^2-1}{16}H_2(m)\sum_{s=r}^\infty p^{2s}=-\frac{q^2}{16}H_2(m).
$$

Inverting proves the displayed refinement.

## Harmonics and a finite classification

Put $f_k(x)=x^{4k}+p^{4k}x^{-4k}$ for $k\ge1$. In the chosen embedding $f_k(\alpha)=2\mathrm{Re}((a+bi)^{4k})$, with the real part taken in the complex embedding. Factoring the difference gives

$$
f_k(R_r)-f_k(\alpha)=(R_r^{4k}-\alpha^{4k})\left(1-\frac{p^{4k}}{(R_r\alpha)^{4k}}\right).
$$

The last factor is a unit. Lifting the exponent on $R_r/\alpha\equiv1\pmod p$ therefore gives valuation $v_p(R_r-\alpha)+v_p(k)$ for the difference. In particular, extra digits at $p\mid k$ follow from taking powers.

For all 609 split primes $p\le10{,}000$, the [exact checks](cm_checks.csv) and the refinement give the following result **for every $r\ge1$** within that prime range.

$$
v_p(R_r-\alpha)=
\begin{cases}
2r+1 & p=149\text{ or }241,\\
2r & \text{otherwise}.
\end{cases}
$$

Indeed, at level one the reciprocal-square sum vanishes modulo $p$ only for 149 and 241. Nonvanishing persists at every level by the complete-block argument. At level two the exceptional sums modulo $p^2$ are $4321=149\cdot29$ and $10363=241\cdot43$, respectively. Each valuation is therefore 1 at all levels $r\ge2$. Direct lifting at $r=1$ gives valuation 3 for each exceptional prime.

Run `python3 verify_cm.py` with assertions enabled to regenerate the table. The program tests all split primes up to 10,000 at level one and all further levels with $p^r\le100{,}000$. It checks 651 ratios, 42 adjacent pairs, 609 exact first-harmonic reconstructions by the Chinese remainder theorem, and 2,604 valuations at $k=1,2,p,p^2$. The binomial ratios use exact integer binomial coefficients, the unit root uses a separate fixed-point lift, and the harmonic traces use modular Gaussian integer powers. The table displays residues of $R_r$ and $\alpha$ modulo $q^3$. The valuation checks use $3r+6$ digits and stop on insufficient precision.

## Euler form and the third exceptional prime

Use Euler numbers $E_n$ defined by the exponential generating function $\mathrm{sech}(z)$, so $E_2=-1$. The explicit relative correction can also be written

$$
\boxed{\displaystyle \frac{R_r}{\alpha}\equiv1+\frac{p^{2r}}4 E_{\varphi(p^r)-2}\pmod{p^{3r}}.}
$$

Indeed put $n=\varphi(q)-2$ and let $\mathcal E_n(x)$ be the Euler polynomial with generating function $2e^{xz}/(e^z+1)$. Its coefficients are integral away from 2. Since $n\ge r$, $j^n$ modulo $q$ is $j^{-2}$ for units and zero for the remaining terms. The even terms below or at $M$ give $H_2(m)/4$ and $H_2(M)\equiv0\pmod q$. Therefore

$$
\frac{H_2(m)}{2}\equiv\sum_{j=0}^M(-1)^j j^n
=\frac{\mathcal E_n(0)+\mathcal E_n(M+1)}{2}
\equiv\frac{E_n}{2^{n+1}}\equiv 2E_n\pmod q.
$$

The equality telescopes by $\mathcal E_n(x+1)+\mathcal E_n(x)=2x^n$ and even $M$. Here $n$ is positive and even, so $\mathcal E_n(0)=0$ and $\mathcal E_n(1/2)=2^{-n}E_n$. The final step uses $2^{\varphi(q)}\equiv1\pmod q$.

In particular, for every split prime and every $r\ge1$,

$$
v_p(R_r-\alpha)>2r\quad\Longleftrightarrow\quad p\mid E_{p-3}.
$$

This follows by reducing the reciprocal-square correction to level one. The right side is a known Euler-number condition. [Meštrović, arXiv:1212.3602](https://arxiv.org/abs/1212.3602) reports exactly 149, 241 and 2,946,901 below ten million. The earlier table independently checks the split primes through ten thousand. We use the published list to select one additional case. We have not repeated the full ten-million search.

### Checking level two in linear time in p

Put $t=(p-1)/4$ and define $H_3$ like $H_2$ with exponent 3. The level-two sum has upper index $tp+t$. Expand $(j+cp)^{-2}\equiv j^{-2}-2cpj^{-3}\pmod{p^2}$ over the complete blocks and the last partial block. The complete-block cubic sum vanishes modulo $p$ by pairing opposite residues. Thus

$$
H_2((p^2-1)/4)\equiv t H_2(p)+H_2(t)-2tpH_3(t)\pmod{p^2}.
$$

For $p=2{,}946{,}901=(-151)^2+1710^2$ the residue is $2{,}060{,}971{,}205{,}469=699369p$. Its valuation is one. A direct modular product gives level-one valuation three. As for 149 and 241, the exact valuation is therefore **$2r+1$ for every $r\ge1$**. The harmonic valuation at these three primes is $2r+1+v_p(k)$.

The [additional checker](euler_check.py) uses the reciprocal sums, independently computes small Euler numbers by the defining recurrence and checks all three exceptional primes with exact modular arithmetic. [Residues](euler_check.csv) include the binomial ratio and the independently lifted root modulo $p^5$.

[Return to the angular family and the reconstruction of its harmonics](HECKE.md)
