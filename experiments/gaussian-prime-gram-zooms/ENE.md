# What can a grammar decide about an eñe product?

The question “Is this eñe product nontrivial?” has a precise answer for one family of framed-shtuka factors. Even there, it matters **which way the digits are written**. Two forward numerals give a language outside the context-free class. Reverse the second numeral and one stack suffices.

There is also a direct application to the grid. The [split covariance](HECKE.md#the-joint-law-over-harmonic-index) is one quarter of the order of vanishing of an eñe product. [Run the checks](ene_check.py) with Python and the two checked-in tables.

## Grammar and meaning

[Vishnikin and Okhotin, Theorem 1 and Corollaries 1–2](https://arxiv.org/pdf/2505.14559#page=21) prove that every context-free language of nonempty words has a nonerasing homomorphic encoding recognized by a categorial grammar assigning one category per encoded symbol. A single word may be replaced by a block. Even inherent ambiguity is possible. Uniqueness is a constraint on the lexicon.

The [parser](ene_check.py) first checks the verb in four noun phrases. It treats *eñe product* as a compound token and gives each token one category. It recognizes the singular in “a shtuka with two legs is mentioned” and “an eñe product of two polynomials is mentioned” and the plural after “two shtukas” and “two eñe products”. In the singular examples a modifier consumes a plural complement and returns an operator on a singular phrase. These decisions say nothing about the objects’ mathematical properties.

For a vague question fix its candidate readings. A yes or no is justified if every admissible reading gives the same answer. Otherwise name the missing choice. For instance, taking the second Frobenius and taking the eñe square give different answers even on the first ghost.

## A yes/no test from the framed-shtuka table

Use the specific family of [Le Blanc, Definition 1.2 and Theorem 2.5, Hexagon v1](https://hexagonmath.org/pdf/2612.03103v1#page=15). The geometric construction supplies local intersection multiplicities for the multiplication table. The following argument uses only its displayed ghost formula. It has no dependence on the global claims in that preprint.

In the determinant convention $[a]=1-aT$, ordinary multiplication adds ghosts, and eñe multiplication $\star$ multiplies them. The series $1$ is Witt zero. In characteristic zero the ghosts $g_k(F)=[T^k]\left(-TF'/F\right)$ determine the series with constant term one by integration. Write $m=p^a u$ and $n=p^b v$ with $p\nmid uv$. Then

$$
g_k(E_{p,m})=p^a\mathbf 1_{\{k=up^j,\ j\ge a\}}.
$$

The two supports meet exactly when $u=v$. Their product on the common support is $p^{a+b}$. Hence

$$
E_{p,m}\star E_{p,n} =
\begin{cases}
1 & u\ne v,\\
E_{p,\mathrm{lcm}(m,n)}^{p^{\min(a,b)}} & u=v.
\end{cases}
$$

The superscript denotes ordinary power. At $p=2$ the pair $(12,24)$ gives a nontrivial product because both odd parts equal 3. The pair $(12,20)$ gives 1. Ghost injectivity in this argument applies before reduction modulo $p$.

**A language obstruction.** Fix $p$. Encode the two positive integers as canonical base-$p$ digit strings separated by a single #. Accept exactly when the product differs from 1. Intersect with the regular language of two binary strings each beginning and ending in 1 and having at least two digits. There are no trailing zeros, so the intersection consists precisely of

$$
1w1\mathbin{\#}1w1,\qquad w\in\{0,1\}^*.
$$

A finite-state transducer can erase the initial and final 1 on each side, retaining the separator. Context-free languages are closed under regular intersection and finite-state transduction (simulate the extra finite control in a pushdown automaton). The image would be the copy language. To see the contradiction directly, pump $0^d1^d\mathbin{\#}0^d1^d$ with pumping length $d$. A pumped piece containing the separator changes its count. Otherwise the pumping window can affect only one side or the two different runs bordering the separator. Deleting the pumped pieces changes at least one run without changing its matching run. Thus the copy language is not context-free. Closure under inverse homomorphism rules out even an encoding of the kind in Theorem 1 for this truth set.

**Reverse the second numeral.** Push the first numeral, pop trailing zeros at the separator, skip the initial zeros on the reversed side, then match the remaining digits by popping. Require an empty stack at the end and check canonical form by finite control. This is deterministic pushdown recognition. The theorem now applies. Reversing a whole numeral is order-sensitive preprocessing outside a letterwise homomorphism. The arithmetic predicate itself has stayed fixed.

## A compatibility test that needs the index

Let $F_d$ be Witt Frobenius, $g_j(F_d A)=g_{dj}(A)$. Write $P_u=E_{p,u}$ for $p\nmid u$ and $d=p^c v$ with $p\nmid v$. The preceding support formula gives

$$
F_d(P_u\star A)=
\begin{cases}
P_{u/v}\star F_d A & v\mid u,\\
1 & v\nmid u.
\end{cases}
$$

Indeed the prime-to-$p$ part of $dj$ is $v$ times that of $j$. A fixed sector is preserved for $d$ a power of $p$. In general the rule has to move the sector or kill it. For example, take $p=2$, $u=1$ and $A=1-T$. Shifting by 2 commutes with this projection. Shifting by 3 after projection gives 1, while projecting after the shift gives $P_1$. So a bare question about compatibility needs the index and the scope of the projection.

The eñe $d$th power raises each ghost to its $d$th power. For $A=(1-T)^2$, all ghosts are 2, so $F_2 A$ still has first ghost 2 and the eñe square has first ghost 4.

## A root multiplicity equals the grid covariance

Use the [normalized split factors](LOCAL.md) $P_{p,k}(T)=(1-u_p^kT)(1-u_p^{-k}T)$, where $u_p=(\pi_p/\bar\pi_p)^2$. In this section $P_{p,k}$ is the two-eigenvalue polynomial, separate from the prime-free projector above. Set $D_{s,k}=\prod_p P_{p,k}^{h_{sp}}$ using ordinary powers for repeated hits. The [tensor product formula of Pérez-Marco, §7](https://arxiv.org/pdf/1911.09140#page=14) pairs every eigenvalue from one list with every eigenvalue from the other. Thus

$$
P_{p,k}\star P_{p,l}=P_{p,k+l}P_{p,|k-l|},\qquad P_{p,0}=(1-T)^2.
$$

For $k,l>0$ a pair $u_p^{\pm k}u_q^{\pm l}$ equals 1 only if $p=q$, $k=l$ and the signs are opposite. This follows by taking Gaussian valuations at $\pi_p$. Consequently in **count units**,

$$
\mathrm{ord}_{T=1}(D_{s,k}\star D_{t,l})
=2\mathbf 1_{k=l}\sum_p h_{sp}h_{tp}
=4\mathbf 1_{k=l}C_{\mathrm{split}}(s,t).
$$

Here $C_{\mathrm{split}}$ is the zero-lag covariance over harmonic index of the split cosine sums. Divide the order by $4N_sN_t$ for hit fractions. This gives an exact interpretation of the matrix used in [spectral allocation](HECKE.md#spectral-allocation-without-ising-smoothing), with no polynomial expansion. At 0.840896× in the first E₁ block the self-product order is $2(11325^2+8^2)=256511378$. Its split variance is $64127844.5$.

This invariant cannot identify which associate was hit. For instance, moving every hit at $2+i$ to $2-i$ preserves the entire polynomial and every eñe comparison, while reversing the imaginary part of the corresponding character. An orientation question requires retaining the sites.

The checker tests eight agreement decisions, 196,608 digit pairs, prime-free projection identities and 15,225 quartics for 609 split primes and $1\le k,l\le5$. It compares direct Gaussian arithmetic to the [binomial reconstruction](CM_REFINEMENT.md) and checks the selected variance against the grid table.
