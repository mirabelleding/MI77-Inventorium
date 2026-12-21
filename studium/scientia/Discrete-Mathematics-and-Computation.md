# Discrete Mathematics and Computation

Number theory, combinatorics, probability, computational complexity, error-correcting codes and finite automata.

## Contents

1. [Divisibility and congruences](#1-divisibility-and-congruences)
2. [Counting and discrete structures](#2-counting-and-discrete-structures)
3. [Probability and conditional distributions](#3-probability-and-conditional-distributions)
4. [Computational complexity](#4-computational-complexity)
5. [Coding theory and Hamming distance](#5-coding-theory-and-hamming-distance)
6. [A linear code over the binary field](#6-a-linear-code-over-the-binary-field)
7. [Automata and state transitions](#7-automata-and-state-transitions)
8. [Worked problems](#8-worked-problems)
9. [Dynamic programming on discrete structures](#9-dynamic-programming-on-discrete-structures)
10. [Random walks on finite graphs](#10-random-walks-on-finite-graphs)
11. [Error models and decoding decisions](#11-error-models-and-decoding-decisions)
12. [Connections and references](#12-connections-and-references)

## 1. Divisibility and congruences

### 1.1 Division with remainder

For $a\in\mathbb Z$ and $b>0$ there are unique integers $q,r$ such that $a=bq+r$ and $0\le r<b$. Existence follows by choosing $q=\lfloor a/b\rfloor$. Two possible remainders differ by a multiple of $b$ whose magnitude is smaller than $b$, proving uniqueness.

Divisibility (整除) $b\mid a$ means $r=0$. Congruence (同余) $a\equiv c\pmod b$ means $b\mid(a-c)$. Congruence is compatible with addition and multiplication.

**Example.** Since $-17=5(-4)+3$, the least nonnegative residue of $-17$ modulo five is 3. Quotients rounded towards zero give a different remainder convention for negative inputs.

### 1.2 Greatest common divisors

From $a=bq+r$, every common divisor of $a,b$ divides $r$, and every common divisor of $b,r$ divides $a$. Consequently $\gcd(a,b)=\gcd(b,r)$.

$$
84=2\cdot30+24,\qquad 30=24+6,\qquad24=4\cdot6.
$$

Back-substitution yields $6=30-24=3\cdot30-84$. More generally, Bézout's identity (裴蜀定理) states that $\gcd(a,b)=ua+vb$ for suitable integers $u,v$ when $a,b$ are not both zero.

### 1.3 Linear congruences

For $n>0$, the equation $ax\equiv c\pmod n$ is equivalent to $ax+ny=c$ for some integer $y$. Writing $d=\gcd(a,n)$, any solution requires $d\mid c$. Conversely, multiplying a Bézout identity by $c/d$ supplies a solution whenever $d\mid c$.

**Example.** For $6x\equiv 8\pmod{14}$, division by the common factor two reduces the modulus as well, giving $3x\equiv4\pmod7$. Thus $x\equiv6\pmod7$, which represents two residues modulo 14, namely 6 and 13.

### 1.4 Simultaneous congruences and periodic schedules

Suppose an event occurs every four days beginning on day one and a second occurs every six days beginning on day three. A simultaneous occurrence satisfies

$$
x\equiv1\pmod4,\qquad x\equiv3\pmod6.
$$

Substitute $x=1+4t$. Then $4t\equiv2\pmod6$, or $2t\equiv1\pmod3$. Hence $t=2+3s$ and $x=9+12s$. The first nonnegative coincidence is day nine. Later coincidences occur every 12 days.

More generally, $x\equiv a\pmod m$ and $x\equiv b\pmod n$ reduce to $mt\equiv b-a\pmod n$. A solution exists exactly when $\gcd(m,n)$ divides $b-a$. Any two solutions differ by a multiple of both moduli, giving uniqueness modulo $\operatorname{lcm}(m,n)$. Coprime periods allow every pair of residues.

### 1.5 Floor sums and counting multiples

For integers $L\le U$ and $d>0$, the number of multiples of $d$ in the closed interval is

$$
\left\lfloor\frac Ud\right\rfloor-
\left\lfloor\frac{L-1}d\right\rfloor.
$$

The formula follows from writing each multiple as $kd$ and counting feasible integer indices. It works across zero. For $[-7,8]$ and $d=3$ the count is $2-(-3)=5$. A direct calculation gives $-6,-3,0,3,6$.

For a half-open interval $[L,U)$, replacing $U$ by $U-1$ avoids counting a shared boundary twice. This convention is useful when partitioning integer timestamps.

## 2. Counting and discrete structures

### 2.1 Product and sum principles

For successive choices with $n_1,\ldots,n_k$ options at each stage regardless of prior choices, the product rule gives $\prod_i n_i$. Mutually exclusive cases add. When cases overlap, inclusion–exclusion gives

$$
|A\cup B|=|A|+|B|-|A\cap B|.
$$

Among integers 1 through 30, ten are multiples of three, six are multiples of five and two are multiples of both. Fourteen are divisible by three or five.

### 2.2 Ordered and unordered sampling

| Sampling $k$ objects from $n$ types | Ordered | Unordered |
|---|---|---|
| With replacement | $n^k$ | $\binom{n+k-1}{k}$ |
| Without replacement | $n!/(n-k)!$ | $\binom nk$ |

The second row assumes $0\le k\le n$. In the first row, an unordered sample corresponds to nonnegative counts summing to $k$. Inserting $n-1$ separators among $k$ identical markers gives the combinations-with-repetition formula.

For a permutation (排列) of a multiset with counts $n_i$ summing to $n$, interchanging equal objects preserves the sequence. Dividing $n!$ by the internal permutation count gives $n!/\prod_i n_i!$.

### 2.3 Recurrences and finite strings

Let $a_n$ count binary strings of length $n$ containing no adjacent ones. For $n\ge2$, strings end in either 0 or 01. Removing the corresponding suffix gives

$$
a_n=a_{n-1}+a_{n-2},\qquad a_0=1,\quad a_1=2.
$$

For $n=4$ the count is eight. Section 7 derives the same recurrence from a transition matrix.

### 2.4 Graphs and paths

A graph (图) $G=(V,E)$ records vertices and edges. In a finite undirected graph each edge contributes twice to the total degree, yielding $\sum_{v\in V}\deg(v)=2|E|$. The number of odd-degree vertices is therefore even.

For a directed graph with adjacency matrix $A$, the element $(A^k)_{ij}$ counts walks of length $k$ from $i$ to $j$. The induction follows by summing over the penultimate vertex. A walk may revisit vertices. A simple path may not.

### 2.5 The binomial theorem and counting by two methods

Expanding $(1+x)^n$ amounts to choosing $x$ from some factors and 1 from the remainder. The coefficient of $x^k$ is $\binom nk$. Multiplying the expansions of $(1+x)^r$ and $(1+x)^s$ and matching the coefficient of $x^k$ gives Vandermonde's identity,

$$
\sum_{j=0}^k\binom rj\binom s{k-j}=\binom{r+s}k.
$$

Terms outside the feasible range contribute zero. The same identity counts samples of size $k$ from two disjoint populations by the number selected from the first population. It supplies the normalization constant of the hypergeometric distribution in Section 3.

### 2.6 Inclusion–exclusion and derangements

A derangement (错排) is a permutation with no fixed points. For each position $i$, let $A_i$ contain permutations fixing $i$. Fixing any particular $j$ positions leaves $(n-j)!$ permutations. Inclusion–exclusion gives

$$
D_n=\sum_{j=0}^n(-1)^j\binom nj(n-j)!
=n!\sum_{j=0}^n\frac{(-1)^j}{j!}.
$$

For four items this gives $24-24+12-4+1=9$. Dividing by $n!$ and taking the limit shows that the probability of no fixed points approaches $e^{-1}$.

### 2.7 Generating functions

For the admissible strings of Section 2.3 define the ordinary generating function (普通生成函数) $A(z)=\sum_{n\ge0}a_nz^n$. Multiply the recurrence by $z^n$ and sum from $n=2$,

$$
A(z)-1-2z=z(A(z)-1)+z^2A(z).
$$

Thus $A(z)=(1+z)/(1-z-z^2)$. The two roots of the characteristic equation $r^2=r+1$ are $\varphi=(1+\sqrt5)/2$ and $\psi=(1-\sqrt5)/2$. The initial conditions determine

$$
a_n=\frac{\varphi^{n+2}-\psi^{n+2}}{\sqrt5}.
$$

Since $|\psi|<1$, the second term vanishes as $n$ grows. The closed form explains the exponential growth rate. Integer recurrences avoid rounding in exact computation.

### 2.8 A direct count without recurrence

If precisely $k$ ones appear at positions $i_1<\cdots<i_k$, then $i_{j+1}\ge i_j+2$. Define $u_j=i_j-(j-1)$. The transformed positions are an ordinary increasing selection from $1,\ldots,n-k+1$. The map is reversible by adding $j-1$ to each position. Therefore

$$
a_n=\sum_{k=0}^{\lfloor(n+1)/2\rfloor}\binom{n-k+1}k.
$$

For $n=5$, this gives $1+5+6+1=13$. The generating function, recurrence and direct count now supply independent checks on the same sequence.

## 3. Probability and conditional distributions

### 3.1 Random variables and independence

On $(\Omega,\mathcal F,\mathbb P)$ a random variable (随机变量) is a measurable mapping. For finite outcomes, $p_X(x)=\sum_{\omega:X(\omega)=x}P(\{\omega\})$. The conditional mass is

$$
p_{X\mid Y}(x\mid y)=\frac{p_{XY}(x,y)}{p_Y(y)},\qquad p_Y(y)>0.
$$

Independence means $p_{XY}(x,y)=p_X(x)p_Y(y)$ everywhere. Conditional independence given $Z$ requires factorization of the conditional law for almost every value of $Z$.

### 3.2 Sampling without replacement

A population of $N$ objects contains $K$ marked objects. A uniform sample of size $n$ without replacement contains $X$ marked objects. Counting subsets gives the hypergeometric law,

$$
P(X=k)=\frac{\binom Kk\binom{N-K}{n-k}}{\binom Nn}.
$$

Write $X=\sum_{i=1}^n I_i$, with $I_i$ indicating a marked draw. For $N>1$, let $p=K/N$. Then

$$
\mathbb E[I_i]=p,\qquad
\mathbb E[I_iI_j]=\frac{K(K-1)}{N(N-1)},\quad i\ne j.
$$

Subtracting $p^2$ gives covariance $-p(1-p)/(N-1)$. Summing the variances and covariances yields

$$
\mathbb E[X]=np,\qquad
\operatorname{Var}(X)=np(1-p)\frac{N-n}{N-1}.
$$

At $n=N$ every object is observed and the variance is zero. The finite-population correction quantifies dependence between draws.

### 3.3 Conditioning on a latent state

Let $Z$ be a state with probabilities $\pi_z$ and $X\mid Z=z\sim\operatorname{Poisson}(\lambda_z)$. Iterated expectation and total variance give

$$
\begin{aligned}
\mathbb E[X]&=\mathbb E[\lambda_Z],\\
\operatorname{Var}(X)&=\mathbb E[\lambda_Z]+\operatorname{Var}(\lambda_Z).
\end{aligned}
$$

For equally likely rates 2 and 8, the unconditional mean is 5 and variance is 14. State variation introduces overdispersion even though each conditional law has equal mean and variance. A time-dependent state process additionally determines dependence across intervals.

### 3.4 Indicator variables and dependencies

Let $F$ be the number of fixed points of a uniformly random permutation of $n\ge2$ objects. For the indicators $I_i=\mathbf1\{\sigma(i)=i\}$,

$$
\mathbb E[I_i]=1/n,\qquad
\mathbb E[I_iI_j]=1/[n(n-1)]\quad(i\ne j).
$$

Linearity gives $\mathbb E[F]=1$. For the variance, first compute $\mathbb E[F(F-1)]$ by counting ordered pairs of distinct fixed positions. There are $n(n-1)$ such pairs, each fixed with probability $1/[n(n-1)]$. Hence $\mathbb E[F^2]=2$ and $\operatorname{Var}(F)=1$.

A mean of one fixed point is compatible with a substantial chance of none. The derangement calculation gives that probability exactly.

### 3.5 Probability generating functions

For a nonnegative integer variable $X$, define $G_X(z)=\mathbb E[z^X]$ for $0\le z\le1$. The coefficients are probabilities. When the moments exist, the left derivatives at unity give $G_X'(1)=\mathbb E[X]$ and $G_X''(1)=\mathbb E[X(X-1)]$.

For independent $X,Y$, $G_{X+Y}=G_XG_Y$. The Poisson law with rate $\lambda$ has generating function

$$
G_X(z)=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda z)^k}{k!}
=e^{\lambda(z-1)}.
$$

Multiplying two such functions adds their rates. This proves closure under independent sums and also identifies where independence enters the reasoning.

### 3.6 Compound counts

Let $N$ count arrivals and let $B_1,B_2,\ldots$ be independent identically distributed batch sizes, independent of $N$. For $S=\sum_{j=1}^N B_j$, conditioning on $N$ gives $G_S(z)=G_N(G_B(z))$. With finite second moments,

$$
\mathbb E[S]=\mathbb E[N]\mathbb E[B],
\qquad
\operatorname{Var}(S)=\mathbb E[N]\operatorname{Var}(B)
+\operatorname{Var}(N)\mathbb E[B]^2.
$$

For $N\sim\operatorname{Poisson}(3)$ and equally likely batch sizes one and three, the expected count is six and the variance is 15. Changes in arrival frequency and batch size can produce the same mean while changing the variance.

## 4. Computational complexity

### 4.1 Asymptotic notation

For eventually nonnegative functions, $f(n)=O(g(n))$ if $f(n)\le Cg(n)$ for some $C>0$ and all sufficiently large $n$. The lower bound $\Omega(g(n))$ reverses the inequality up to a constant. A tight bound $\Theta(g(n))$ requires both.

Complexity statements depend on the measurement unit. An integer $N>0$ occupies $\lfloor\log_2 N\rfloor+1$ bits. A loop executing $N$ times is linear in the value and exponential in its bit length in the worst case.

### 4.2 Time and auxiliary space

The recurrence in Section 2 can be evaluated by enumerating all $2^n$ strings, by retaining a table of $n+1$ counts or by retaining only the previous two counts.

```python
def count_admissible_strings(length):
    if length < 0:
        raise ValueError("Length must be nonnegative.")

    previous, current = 1, 2

    for _ in range(length):
        previous, current = current, previous + current

    return previous


assert [count_admissible_strings(i) for i in range(6)] == [1, 2, 3, 5, 8, 13]
```

This implementation uses $\Theta(n)$ additions and a constant number of integer variables. Since the count grows as a Fibonacci sequence, the final answer has $\Theta(n)$ bits. Under linear-cost integer addition the cumulative bit cost is $\Theta(n^2)$ and peak auxiliary storage is $\Theta(n)$ bits.

### 4.3 Decision problems

A decision problem associates a yes/no answer with each encoded input. The class P consists of languages decidable in deterministic polynomial time. NP consists of languages whose positive instances have polynomial-length certificates verifiable in deterministic polynomial time. These definitions use input length and worst-case bounds. Measured latency on one input distribution is a separate empirical quantity.

### 4.4 Divide-and-conquer recurrences

Suppose a procedure splits a problem of size $n=2^k$ into two equal parts and spends $cn$ work combining the results. For $T(n)=2T(n/2)+cn$, dividing by $n$ gives

$$
\frac{T(n)}n=\frac{T(n/2)}{n/2}+c.
$$

Iteration terminates after $\log_2 n$ levels, giving $T(n)=nT(1)+cn\log_2n$. Each level contributes the same total work. This explains the $\Theta(n\log n)$ time of standard merge sort under constant-cost comparisons.

### 4.5 Amortized cost

Consider a dynamic array that doubles capacity whenever it fills. An expansion copying $k$ elements costs $\Theta(k)$, but across $n$ appends the total number of copied elements is bounded by $1+2+4+\cdots<2n$, with the sum ending at the last capacity below $n$. Including the new writes gives fewer than $3n$ element operations.

The amortized cost per append is constant. No distribution over operation sequences is assumed. Average-case analysis, in contrast, takes an expectation under a specified input distribution.

### 4.6 Exact computation and independent checks

```python
from itertools import product
from math import comb


def count_by_positions(n):
    return sum(
        comb(n - k + 1, k)
        for k in range((n + 1) // 2 + 1)
    )


def count_by_enumeration(n):
    return sum(
        "11" not in "".join(word)
        for word in product("01", repeat=n)
    )


for n in range(12):
    assert count_by_positions(n) == count_by_enumeration(n)
```

Enumeration gives a direct interpretation of the constraint and is useful for small fixtures. The number of candidates doubles with each additional position. The sum uses only linearly many binomial coefficients, although the cost of an individual coefficient depends on the size of the integers.

## 5. Coding theory and Hamming distance

### 5.1 Binary block codes

A binary block code (分组码) $C\subseteq\{0,1\}^n$ contains valid codewords. A linear code of dimension $k$ is a subspace of $\mathbb F_2^n$ containing $2^k$ words. Its rate is $R=k/n$.

The **Hamming distance** (汉明距离) counts differing coordinates,

$$
d(x,y)=\sum_{i=1}^n\mathbf1\{x_i\ne y_i\}.
$$

For a linear code the minimum distance between distinct words equals the smallest nonzero codeword weight, since $x-y$ belongs to the code.

### 5.2 Error detection and correction

If $d_{\min}=d$, fewer than $d$ changed bits cannot turn one codeword into another. Unique correction of up to $t$ errors requires disjoint radius-$t$ neighbourhoods, equivalent to $2t<d$. Thus the guaranteed correction radius is $\lfloor(d-1)/2\rfloor$.

Each binary neighbourhood contains $\sum_{i=0}^t\binom ni$ words. Counting disjoint neighbourhoods in the ambient space gives the Hamming bound

$$
|C|\sum_{i=0}^{t}\binom ni\le2^n.
$$

Source coding exploits redundancy to reduce expected length. Channel coding introduces controlled redundancy to recover from transmission errors.

### 5.3 Parity and repetition

A single parity bit appended to $k$ information bits produces a code of length $k+1$. Every valid word has even weight, so any odd number of changes is detectable. A pair of changed bits preserves parity. The minimum distance is two, leaving no guaranteed correction radius beyond zero.

A threefold repetition code maps zero to 000 and one to 111. The minimum distance is three, so majority decoding corrects one error. For independent bit errors of probability $p$, the probability of a wrong majority is

$$
\binom32p^2(1-p)+p^3=3p^2-2p^3.
$$

At $p=0.1$ this is 0.028, at the cost of three channel uses per bit. Perfectly correlated errors would remove the benefit, since all three copies would then change together.

### 5.4 Rate and redundancy

In a linear $[n,k]$ code, a full-row-rank generator matrix $G$ has shape $k\times n$. A parity-check matrix $H$ has $n-k$ independent rows and satisfies $GH^\top=0$. Every word $uG$ lies in the kernel of $H$ under the corresponding column convention. Equal dimensions establish that all valid words arise this way.

For systematic form $G=[I_k\;P]$ over the binary field, one may take $H=[P^\top\;I_{n-k}]$. The product vanishes because $P+P=0$. The systematic representation exposes the information coordinates directly.

## 6. A linear code over the binary field

### 6.1 Parity-check representation

Take the seven nonzero binary columns of height three and form

$$
H=\begin{pmatrix}
1&0&1&0&1&0&1\\
0&1&1&0&0&1&1\\
0&0&0&1&1&1&1
\end{pmatrix}.
$$

The code $C=\ker H$ has dimension $7-3=4$ because columns 1, 2 and 4 span $\mathbb F_2^3$. No column is zero and no pair coincides. Thus no nonzero word of weight one or two belongs to the kernel. Columns 1, 2 and 3 sum to zero, establishing $d_{\min}=3$.

### 6.2 Syndrome calculation

For received vector $r=c+e$, the syndrome (伴随式) is $s=Hr=He$. Under a single-bit error at position $j$, $s$ equals column $j$. For position 6 it is $(0,1,1)^\top$. Two errors can produce the same syndrome as a single error. Correction therefore depends on the assumed error model.

The code has $16(1+7)=128=2^7$ vectors across its radius-one neighbourhoods, attaining the bound.

```python
from itertools import product

columns = (1, 2, 3, 4, 5, 6, 7)


def syndrome(bits):
    value = 0
    for bit, column in zip(bits, columns, strict=True):
        if bit:
            value ^= column
    return value


words = [
    bits for bits in product((0, 1), repeat=7)
    if syndrome(bits) == 0
]
assert len(words) == 16
assert min(sum(word) for word in words if any(word)) == 3

for word in words:
    for index in range(7):
        received = list(word)
        received[index] ^= 1
        assert syndrome(received) == index + 1
```

The integers encode the three column entries from least to most significant bit. XOR performs coordinatewise addition in $\mathbb F_2^3$.

### 6.3 A worked encoding

Take data bits $(a,b,c,d)$ at positions $3,5,6,7$ in the code above. Writing $p_1,p_2,p_4$ for the three parity coordinates, the three check equations yield

$$
p_1=a+b+d,\quad p_2=a+c+d,\quad p_4=b+c+d
$$

in $\mathbb F_2$. For $(1,0,1,1)$ the parity values are $(0,1,0)$ and the seven-bit codeword is 0110011. Toggling position six gives 0110001. The three parity checks return $(0,1,1)$, identifying the changed position under the one-error assumption.

## 7. Automata and state transitions

### 7.1 Deterministic finite automata

A deterministic finite automaton (确定有限自动机) is a tuple $(Q,\Sigma,\delta,q_0,F)$ consisting of states, alphabet, transition function, initial state and accepting set. Extend the transition function to words by

$$
\delta^*(q,\varepsilon)=q,\qquad
\delta^*(q,wa)=\delta(\delta^*(q,w),a).
$$

A word $w$ is accepted exactly when $\delta^*(q_0,w)\in F$. Two prefixes reaching the same state admit identical acceptance behaviour under every common continuation.

### 7.2 A remainder as sufficient state

Read a binary numeral from left to right. Appending bit $b$ to value $v$ gives $2v+b$. To track divisibility by three, the state need only retain $r=v\bmod3$.

| Current state | Read 0 | Read 1 |
|---|---:|---:|
| 0 | 0 | 1 |
| 1 | 2 | 0 |
| 2 | 1 | 2 |

Start in 0 and accept in 0, with the empty string interpreted as zero. The word `110` follows $0\to1\to0\to0$ and represents six. State 0 is distinguished from the others by the empty continuation. States 1 and 2 are distinguished by appending 1. All three are reachable and pairwise distinguishable, so three states are necessary.

### 7.3 Counting accepted words

For strings avoiding adjacent ones, retain two live states representing an empty prefix or final zero, and a final one. A second consecutive one enters a rejecting sink. Omitting the sink from the count, let $u_n,v_n$ count prefixes in the two live states.

$$
\begin{pmatrix}u_{n+1}\\v_{n+1}\end{pmatrix}
=\begin{pmatrix}1&1\\1&0\end{pmatrix}
\begin{pmatrix}u_n\\v_n\end{pmatrix},
\qquad (u_0,v_0)=(1,0).
$$

Since $a_n=u_n+v_n$, $u_{n+1}=a_n$ and $v_{n+1}=u_n$, the recurrence from Section 2 follows. The matrix counts transitions. A Markov transition matrix instead assigns probabilities to transitions and must account for all probability mass, including any rejecting state.

### 7.4 Product automata

Suppose one automaton tracks whether a word contains consecutive ones, and a second tracks the remainder modulo three. A state pair records both pieces of information. Under an input symbol, update each coordinate using its own transition. Accept a pair precisely when both component states accept.

The Cartesian product bounds the number of states by the product of the two state counts. Some pairs may be unreachable, and several rejecting pairs may have identical future behaviour. The construction proves closure of regular languages under intersection.

```python
from itertools import product


def accepts(word):
    remainder = 0
    previous = 0
    for bit in word:
        if previous == bit == 1:
            return False
        remainder = (2 * remainder + bit) % 3
        previous = bit
    return remainder == 0


for size in range(9):
    for bits in product((0, 1), repeat=size):
        text = "".join(map(str, bits))
        expected = "11" not in text and int(text or "0", 2) % 3 == 0
        assert accepts(bits) == expected
```

### 7.5 Deterministic and nondeterministic state

A nondeterministic finite automaton associates a state and symbol with a set of possible successors. The active set after a prefix is sufficient to continue the computation. Treating this set as one deterministic state yields the subset construction, with at most $2^m$ states for an $m$-state automaton. A subset accepts when it intersects the original accepting set. If empty transitions are permitted, include all states reachable by such transitions before and after each symbol.

### 7.6 What finite memory cannot retain

The language $\{0^n1^n:n\ge0\}$ requires an unbounded equality check. Suppose an automaton has $m$ states. Among the $m+1$ prefixes $\varepsilon,0,00,\ldots,0^m$, two of different lengths $i<j$ must reach the same state. Appending $i$ ones should accept the shorter prefix and reject the longer one. Equal states cannot make that distinction. Therefore no finite automaton recognizes this language.

## 8. Worked problems

**Counting with a circular boundary.** For $n\ge3$ labelled positions on a circle, count binary assignments without adjacent ones, including the edge from the last position to the first. If the first bit is zero, $a_{n-1}$ strings remain. If it is one, both neighbours must be zero and $a_{n-3}$ strings remain. For four positions the count is $5+2=7$. Quotienting by rotations is a separate counting problem.

**A sampling consistency check.** From ten items, three marked, select four without replacement. The chance of at least one marked item is $1-\binom74/\binom{10}4=5/6$. The expected number is $4(3/10)=1.2$. The probability and expected count answer different questions.

**An arrival count conditioned on state.** Suppose the latent rate is equally likely to be two or eight and two counts are independent conditional on that common rate. The total covariance formula gives $\operatorname{Cov}(X_1,X_2)=\operatorname{Var}(\lambda)=9$. Each marginal variance is 14, so the correlation is $9/14$. If the rate is independently resampled for each count, the marginal laws remain identical while the covariance becomes zero.

## 9. Dynamic programming on discrete structures

### 9.1 State as a summary of a prefix

A dynamic program (动态规划) groups partial solutions according to the information needed to evaluate their continuations. Two prefixes may be different as strings yet have the same set of allowable suffixes. Merging them preserves the total count provided the multiplicity of each state is retained.

For binary strings with no consecutive ones, the last bit is sufficient. For simultaneous divisibility by three, the remainder also matters. The state becomes $(b,r)$ with $b\in\{0,1\}$ and $r\in\{0,1,2\}$. Let $D_i(b,r)$ count admissible prefixes of length $i$ having that state.

The empty prefix has $D_0(0,0)=1$ and all other counts zero. For a permissible new digit $a$, meaning $ab=0$, the transition is

$$
D_{i+1}(a,(2r+a)\bmod3)\mathrel{+}=D_i(b,r).
$$

The update accumulates counts from all predecessors. The desired total is $D_n(0,0)+D_n(1,0)$. Leading zeros are permitted and the empty word represents zero.

```python
from collections import Counter
from itertools import product


def count_accepted_words(length, modulus):
    if length < 0 or modulus < 1:
        raise ValueError("Invalid length or modulus.")
    counts = Counter({(0, 0): 1})
    for _ in range(length):
        updated = Counter()
        for (previous, remainder), count in counts.items():
            for digit in (0, 1):
                if previous and digit:
                    continue
                next_remainder = (2 * remainder + digit) % modulus
                updated[digit, next_remainder] += count
        counts = updated
    return counts[0, 0] + counts[1, 0]


for length in range(10):
    words = ["".join(bits) for bits in product("01", repeat=length)]
    for modulus in (1, 2, 3, 5):
        expected = sum(
            "11" not in word and int(word or "0", 2) % modulus == 0
            for word in words
        )
        assert count_accepted_words(length, modulus) == expected
```

For modulus $m$, a layer contains at most $2m$ states with at most two outgoing transitions each. The number of arithmetic updates is $O(nm)$ and two adjacent layers require $O(m)$ count variables. Precise bit complexity also depends on the growing counts.

### 9.2 State aggregation and transition matrices

Index the states and form a matrix $A$ whose entry $A_{ij}$ counts labels taking state $i$ to state $j$. With an initial row vector $u$ and accepting column vector $v$, the accepted word count is $uA^nv$. Matrix multiplication sums over the intermediate states and multiplies the number of choices along adjacent path segments.

The matrix formula assumes a deterministic automaton when counting distinct words. In a nondeterministic automaton, several paths can represent the same word. The matrix would count paths with multiplicity. A conversion to deterministic states or a separate proof of unambiguous acceptance is then needed.

### 9.3 A common recurrence under different operations

The algebra used to aggregate paths changes the quantity being computed. For a directed acyclic graph, process vertices in topological order and combine contributions from incoming edges.

| Objective | Extend a path | Combine alternatives | Initial source value |
|---|---|---|---|
| Reachability | Logical AND | Logical OR | True |
| Path counts | Multiply multiplicities | Add | 1 |
| Shortest length | Add edge length | Minimum | 0 |
| Largest probability of a single path | Multiply probabilities | Maximum | 1 |
| Total probability across disjoint paths | Multiply conditional probabilities | Add | 1 |

For example, two paths with probabilities $0.3$ and $0.2$ have maximum probability $0.3$ but combined mass $0.5$ if their events are disjoint. The same distinction separates selecting the most probable latent path from summing over all possible latent paths in a hidden-state model.

### 9.4 Topological ordering and dependency graphs

A topological order of a directed graph places every predecessor before its successors. A finite directed acyclic graph has a vertex of indegree zero. Otherwise, following predecessors indefinitely in a finite graph eventually repeats a vertex and gives a directed cycle.

Removing a zero-indegree vertex and repeating constructs an order. Maintaining outstanding indegrees lets each edge be processed once. With adjacency lists the cost is $O(|V|+|E|)$. If unprocessed vertices remain after the ready set becomes empty, the remaining graph contains a cycle. Some remaining vertices may merely depend on that cycle.

```python
from graphlib import TopologicalSorter

dependencies = {
    "observations": set(),
    "calendar": set(),
    "features": {"observations", "calendar"},
    "summary": {"observations"},
    "forecast": {"features", "summary"},
}

order = list(TopologicalSorter(dependencies).static_order())
position = {node: i for i, node in enumerate(order)}
assert all(
    position[parent] < position[node]
    for node, parents in dependencies.items()
    for parent in parents
)
```

The assertion verifies the partial order without imposing an arbitrary order on independent calculations.

## 10. Random walks on finite graphs

### 10.1 Transition probabilities from adjacency

Let $A$ be the symmetric adjacency matrix of a connected undirected simple graph with at least two vertices. Write $d_i=\sum_j A_{ij}$ and let $D$ be the diagonal degree matrix. A walker choosing a neighbour uniformly has transition matrix $P=D^{-1}A$.

The stationary mass at a vertex is proportional to degree,

$$
\pi_i=\frac{d_i}{2|E|}.
$$

Indeed $\pi_iP_{ij}=A_{ij}/(2|E|)=\pi_jP_{ji}$. Summing over $i$ establishes stationarity. This detailed-balance identity also explains why high-degree vertices receive more visits even when the choice among available edges is uniform.

### 10.2 Stationarity and convergence

On the three-vertex path, degrees are $(1,2,1)$ and stationary probabilities are $(1/4,1/2,1/4)$. A walk started at the centre returns to the centre at every even time and visits an endpoint at every odd time. Its distribution oscillates indefinitely.

The stationary distribution exists despite this periodicity. Adding a positive probability of remaining in place can remove the period. For $P'=(I+P)/2$, every stationary distribution of $P$ is stationary for $P'$ as well. Irreducibility and the positive self-loops then imply convergence on a finite connected graph.

### 10.3 First-step decomposition

Place absorbing boundaries at 0 and $N$ on an integer line. From interior state $i$, move to either neighbour with probability one half. Let $h_i$ be the probability of reaching $N$ before 0. Conditioning on the first move gives

$$
h_i=\tfrac12(h_{i-1}+h_{i+1}),\quad h_0=0,\quad h_N=1.
$$

Consecutive differences are equal, hence $h_i=i/N$. The expected absorption time $t_i$ includes one step before continuing,

$$
t_i=1+\tfrac12(t_{i-1}+t_{i+1}),\qquad t_0=t_N=0.
$$

Its second difference equals $-2$. The quadratic $t_i=i(N-i)$ satisfies both boundaries and the recurrence. The difference between any two solutions would be linear with zero endpoints, establishing uniqueness.

**Worked example.** With boundaries 0 and 10 and initial state 3, the upper-boundary probability is 0.3 and the expected time to absorption is 21 steps. Moving the starting point to 7 changes the probability to 0.7 and leaves the mean duration unchanged by reflection symmetry.

## 11. Error models and decoding decisions

### 11.1 Nearest-neighbour decoding

Consider a binary symmetric channel with independent bit changes of probability $0<p<1/2$. Given a transmitted codeword $c$ of length $n$, the probability of receiving $r$ is

$$
P(r\mid c)=p^{d(r,c)}(1-p)^{n-d(r,c)}.
$$

Taking logarithms separates a constant term $n\log(1-p)$ from $d(r,c)\log[p/(1-p)]$. The coefficient of the distance is negative. Maximizing the likelihood therefore minimizes Hamming distance.

With nonuniform prior probabilities, maximizing the posterior adds $\log P(c)$ to the objective. Two candidate words at equal distance need not have the same posterior probability. With position-specific error rates the log likelihood instead induces a weighted distance.

### 11.2 Errors and erasures

An erasure identifies the location of an unknown symbol. An error changes a symbol at an unknown location. Suppose $s$ locations are erased and at most $t$ of the retained coordinates are wrong. If two codewords were both consistent with the observation, they could differ at up to $s$ erased coordinates and at most $2t$ observed coordinates. Hence unique recovery is guaranteed when

$$
2t+s<d_{\min}.
$$

A distance-three code can therefore guarantee correction of one unknown error or two known erasures. The same distance does not guarantee simultaneous correction of one error and one erasure.

### 11.3 Exact success probability for the seven-bit code

The radius-one neighbourhoods in Section 6 partition the entire binary space. Under nearest-neighbour decoding, an original word is recovered exactly when zero or one bit changes. For independent changes of probability $p$,

$$
P(\text{correct block})=(1-p)^7+7p(1-p)^6.
$$

At $p=0.01$, the block failure probability is approximately 0.002031. This is a probability of a whole decoded block being wrong. It differs from the expected fraction of incorrect information bits.

```python
from math import comb, isclose

p = 0.01
failure = sum(
    comb(7, errors) * p**errors * (1 - p)**(7 - errors)
    for errors in range(2, 8)
)
assert isclose(failure, 1 - (1 - p)**7 - 7*p*(1 - p)**6)
```

## 12. Connections and references

- [Abstract algebra](Abstract-Algebra.md) develops quotient structures and rank–nullity.
- [Information theory](Information-Theory.md) covers source coding, noise and channel capacity.
- [Stochastic processes](https://github.com/mirabelleding/MI77-Inventorium/blob/main/notes_archives/sci/stochastic_processes.md) extends the state model to dependent random observations.
- [MIT Mathematics for Computer Science](https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/)
- [MIT Automata, Computability, and Complexity](https://ocw.mit.edu/courses/6-045j-automata-computability-and-complexity-spring-2011/)
- [MIT Principles of Discrete Applied Mathematics](https://ocw.mit.edu/courses/18-200-principles-of-discrete-applied-mathematics-spring-2024/)
