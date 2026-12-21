# Information Theory

Information measures, statistical dependence, stochastic sources, lossless coding and communication over noisy channels.

## Contents

1. [Self-information and entropy](#1-self-information-and-entropy)
2. [Joint and conditional entropy](#2-joint-and-conditional-entropy)
3. [Divergence and statistical dependence](#3-divergence-and-statistical-dependence)
4. [Information under successive transformations](#4-information-under-successive-transformations)
5. [Generalized entropy](#5-generalized-entropy)
6. [Entropy rate of stochastic processes](#6-entropy-rate-of-stochastic-processes)
7. [Source coding](#7-source-coding)
8. [Channel capacity](#8-channel-capacity)
9. [Numerical evaluation](#9-numerical-evaluation)
10. [Continuous distributions](#10-continuous-distributions)
11. [Worked problems](#11-worked-problems)
12. [Estimation from finite samples](#12-estimation-from-finite-samples)
13. [Memory, observation and prediction](#13-memory-observation-and-prediction)
14. [Continuous information and Gaussian models](#14-continuous-information-and-gaussian-models)
15. [Connections and references](#15-connections-and-references)

## 1. Self-information and entropy

### 1.1 Information associated with an outcome

Let $X$ have probability mass function $p$ on a finite alphabet $\mathcal X$. Unless stated otherwise, logarithms use base two and information is measured in bits.

For independent events with probabilities $u,v$, additive information requires $i(uv)=i(u)+i(v)$. If $i$ is continuous and decreasing, applying the equation to $u=2^{-s}$ gives a continuous additive function of $s$. Normalizing $i(1/2)=1$ yields

$$
i(x)=-\log_2 p(x).
$$

An event of probability one conveys zero **self-information** (自信息). The expected value is **Shannon entropy** (香农熵),

$$
H(X)=-\sum_x p(x)\log_2 p(x),
\qquad 0\log_2 0:=0.
$$

### 1.2 A discrete source

| Symbol | Probability | Information in bits | Contribution to entropy |
|---|---:|---:|---:|
| A | 1/2 | 1 | 0.5 |
| B | 1/4 | 2 | 0.5 |
| C | 1/8 | 3 | 0.375 |
| D | 1/8 | 3 | 0.375 |

The entropy is $1.75$ bits per symbol. A fixed-length representation uses two bits per symbol. Section 7 constructs a code attaining the lower average.

### 1.3 Binary entropy

For $X\sim\operatorname{Bernoulli}(p)$,

$$
h_2(p)=-p\log_2p-(1-p)\log_2(1-p).
$$

On $0<p<1$, differentiation gives

$$
h_2'(p)=\log_2\frac{1-p}{p},
\qquad h_2''(p)=-\frac{1}{p(1-p)\ln 2}.
$$

Strict concavity and symmetry give the unique maximum $h_2(1/2)=1$. In a binary decision tree, the entropy reduction from a split depends on both child distributions and their sample weights.

### 1.4 Grouping outcomes

Suppose an observation is reported in two stages. The first identifies a group $G=g(X)$. The second identifies the exact outcome within that group. For the source above let group 0 contain A and group 1 contain B, C and D. Each group has probability one half. Group 0 leaves no uncertainty. In group 1 the conditional probabilities are $1/2,1/4,1/4$.

The expected information conveyed by the two stages is

$$
1+\tfrac12(0)+\tfrac12(1.5)=1.75.
$$

More generally, write $p(x)=p(g)p(x\mid g)$ for $g=g(x)$. Splitting the logarithm and collecting outcomes within groups gives $H(X)=H(G)+H(X\mid G)$. This identity explains why a tree of binary questions can represent a source with many possible outcomes.

### 1.5 The maximum-entropy distribution on a finite alphabet

For a distribution $p$ on $m$ symbols, concavity of the logarithm gives

$$
H(p)=\mathbb E_p\left[\log_2\frac1{p(X)}\right]
\le\log_2\mathbb E_p\left[\frac1{p(X)}\right]
=\log_2|\operatorname{supp}p|\le\log_2 m.
$$

Equality in the first inequality requires equal positive masses. Equality in the second requires full support. The uniform distribution is therefore the unique maximizer. Constraints on moments or allowable sequences can change this conclusion.

## 2. Joint and conditional entropy

### 2.1 Chain rule

Write $p(x,y)=p(x)p(y\mid x)$ on the support of the joint distribution. Expanding the logarithm gives

$$
\begin{aligned}
H(X,Y)
&=-\sum_{x,y}p(x,y)\log p(x)
  -\sum_{x,y}p(x,y)\log p(y\mid x)\\
&=H(X)+\sum_x p(x)H(Y\mid X=x)\\
&=H(X)+H(Y\mid X).
\end{aligned}
$$

**Joint entropy** (联合熵) measures uncertainty in the pair. **Conditional entropy** (条件熵) averages the residual uncertainty after observing a variable. For a discrete distribution it vanishes exactly when the predicted variable is almost surely a function of the observed variable.

Repeated application gives

$$
H(X_1,\ldots,X_n)=\sum_{i=1}^n H(X_i\mid X_1,\ldots,X_{i-1}).
$$

### 2.2 Conditioning on a particular outcome

The average satisfies $H(Y\mid X)\le H(Y)$. A specific outcome can increase uncertainty. Suppose $P(X=1)=0.1$, $Y=0$ whenever $X=0$, and $Y$ is a fair bit when $X=1$. Then

$$
H(Y)=h_2(0.05)\approx0.2864,\quad
H(Y\mid X=1)=1,\quad H(Y\mid X)=0.1.
$$

This distinction matters when interpreting uncertainty within small subpopulations.

### 2.3 Reading a joint distribution

Suppose an outcome $Y$ and a binary observation $X$ have the following joint probabilities.

| | $Y=0$ | $Y=1$ | Total |
|---|---:|---:|---:|
| $X=0$ | 0.45 | 0.05 | 0.50 |
| $X=1$ | 0.15 | 0.35 | 0.50 |
| Total | 0.60 | 0.40 | 1.00 |

The rows normalize to conditional positive probabilities 0.1 and 0.7. The total prior entropy of $Y$ is $h_2(0.4)\approx0.9710$ bits. Observing $X$ leaves

$$
H(Y\mid X)=0.5h_2(0.1)+0.5h_2(0.7)\approx0.6751.
$$

The joint entropy is $1+0.6751=1.6751$ bits. Reversing the chain rule gives $H(X\mid Y)\approx0.7042$ bits. The two conditional entropies differ because the marginal entropies differ.

### 2.4 Total correlation

For $n$ variables, the difference $\sum_i H(X_i)-H(X_1,\ldots,X_n)$ measures the gap between separate and joint descriptions. Repeated use of the chain rule expresses it as

$$
\sum_{i=2}^n I(X_i;X_1,\ldots,X_{i-1}).
$$

Each term is nonnegative. The sum vanishes exactly under mutual independence. Pairwise independence is insufficient. Three variables consisting of two independent fair bits and their parity have three bits of marginal entropy in total yet only two bits jointly.

## 3. Divergence and statistical dependence

### 3.1 Relative entropy

For distributions $P,Q$ with masses $p,q$, their **Kullback–Leibler divergence** (相对熵) is

$$
D_{\mathrm{KL}}(P\Vert Q)=\sum_{x:p(x)>0}p(x)\log_2\frac{p(x)}{q(x)}.
$$

A positive $p(x)$ with zero $q(x)$ gives infinite divergence. Otherwise Jensen's inequality for $-\log$ gives

$$
D_{\mathrm{KL}}(P\Vert Q)
\ge -\log_2\sum_{x:p(x)>0} q(x)\ge0.
$$

Equality holds exactly for $P=Q$. Reversing the arguments generally changes the value.

### 3.2 Cross-entropy and prediction

The expected log loss under a predictive distribution $Q$ is

$$
H(P,Q)=-\mathbb E_P[\log_2 q(X)]=H(P)+D_{\mathrm{KL}}(P\Vert Q).
$$

For the source in Section 1, a uniform forecast assigns each symbol probability $1/4$. Its expected loss is two bits. The excess loss is $2-1.75=0.25$ bits per observation. Natural-log likelihoods are expressed in nats and convert to bits by division by $\ln 2$.

### 3.3 Mutual information

The **mutual information** (互信息) of two variables is the divergence from their independent product distribution,

$$
\begin{aligned}
I(X;Y)&=D_{\mathrm{KL}}(P_{XY}\Vert P_XP_Y)\\
&=H(X)+H(Y)-H(X,Y)\\
&=H(Y)-H(Y\mid X).
\end{aligned}
$$

It is symmetric and vanishes exactly under independence. If $X$ is uniform on $\{-1,0,1\}$ and $Y=X^2$, then $\operatorname{Cov}(X,Y)=0$ by symmetry, while $I(X;Y)=h_2(1/3)>0$.

### 3.4 Decision-tree information gain

For class label $Y$ and branch assignment $B$, empirical information gain equals $\widehat I(Y;B)$. A balanced node with ten observations splits into two equal children with positive-class proportions $4/5$ and $1/5$. Its gain is

$$
1-\tfrac12 h_2(4/5)-\tfrac12 h_2(1/5)\approx0.2781\text{ bits}.
$$

The quantity describes this empirical split. Generalization requires separate evaluation on unseen data.

### 3.5 Expected posterior change

Bayes' rule gives an alternative interpretation of mutual information,

$$
I(X;Y)=\sum_x p(x)D_{\mathrm{KL}}(P_{Y\mid X=x}\Vert P_Y).
$$

For the preceding table, the distributions after observing $X$ are $(0.9,0.1)$ and $(0.3,0.7)$. The prior is $(0.6,0.4)$. Averaging the two posterior divergences gives approximately 0.2958 bits. This agrees with the entropy reduction when calculated before rounding.

The posterior perspective explains why the realized information gain can vary substantially across branches. A rare event may produce a large posterior change and contribute little to the average after weighting by its probability.

### 3.6 Log loss and the likelihood objective

For independent observations $x_1,\ldots,x_n$ drawn from a categorical model $q_\theta$, group the terms by observed value. Let $n_a$ be the count for category $a$. Then

$$
-\frac1n\sum_{i=1}^n\log_2 q_\theta(x_i)
=-\sum_a\frac{n_a}{n}\log_2 q_\theta(a)
=H(\widehat P)+D_{\mathrm{KL}}(\widehat P\Vert Q_\theta).
$$

The empirical entropy is constant with respect to $\theta$. Minimizing the average negative log likelihood is equivalent to minimizing the displayed divergence. For a conditional sequence model the likelihood factors into one-step conditional terms. Replacing those terms with marginal frequencies discards the modelled dependence.

### 3.7 A second-order approximation

For positive masses $p_i$, consider $q_i=p_i+\delta_i$ with $\sum_i\delta_i=0$ and small relative changes. Expanding $-\ln(1+\delta_i/p_i)$ gives

$$
D_{\mathrm{KL}}(P\Vert Q)
=\frac1{2\ln2}\sum_i\frac{\delta_i^2}{p_i}
+O\left(\sum_i\frac{|\delta_i|^3}{p_i^2}\right).
$$

The linear term cancels by normalization. The same absolute change in a small probability receives more weight. This approximation requires relative perturbations to remain small and does not extend through a zero mass.

## 4. Information under successive transformations

### 4.1 Conditional mutual information

Define $I(X;Y\mid Z)$ as the expected divergence between the conditional joint distribution and the product of the conditional marginals. Expanding yields

$$
I(X;Y\mid Z)=H(X\mid Z)-H(X\mid Y,Z)\ge0.
$$

Conditional dependence can arise even for marginally independent variables. For independent fair bits $X,Y$, let $Z=X\oplus Y$. Given $Z$, each bit determines the other. Thus $I(X;Y)=0$ and $I(X;Y\mid Z)=1$.

### 4.2 Data processing inequality

For a Markov chain $X\to Y\to Z$, conditional independence gives $I(X;Z\mid Y)=0$. Expand the same quantity in both orders,

$$
\begin{aligned}
I(X;Y,Z)&=I(X;Y)+I(X;Z\mid Y)\\
&=I(X;Z)+I(X;Y\mid Z).
\end{aligned}
$$

Hence $I(X;Z)\le I(X;Y)$. Equality holds precisely when $I(X;Y\mid Z)=0$. For a feature transformation $Z=g(Y)$, this is the condition that the discarded detail carries no additional information about $X$ given $Z$.

### 4.3 Sufficient statistics and aggregation

Let $X_1,\ldots,X_n$ be conditionally independent Bernoulli observations given a parameter $\Theta$ with a finite prior. For a realized sequence containing $k$ ones,

$$
P(X_1=x_1,\ldots,X_n=x_n\mid\Theta=\theta)=\theta^k(1-\theta)^{n-k}.
$$

The posterior distribution depends on the sample only through $K=\sum_i X_i$. Thus $I(\Theta;X_1,\ldots,X_n\mid K)=0$ and $I(\Theta;K)=I(\Theta;X_1,\ldots,X_n)$. The count preserves all information about this parameter in this model.

If the probability of a one depends on the preceding observation, two sequences with identical counts can have different likelihoods. In a binary Markov chain the transition counts and initial state provide a more appropriate summary.

### 4.4 An entropy bound on classification error

Let $Y$ take $m\ge2$ possible labels and let $\widehat Y$ be a deterministic function of observations $X$. Define the error indicator $E=\mathbf1\{Y\ne\widehat Y\}$ and $p_e=P(E=1)$. Since $E$ is determined by $X,Y$,

$$
H(Y\mid X)=H(E\mid X)+H(Y\mid E,X)
\le h_2(p_e)+p_e\log_2(m-1).
$$

When the classification is correct, $X$ identifies $Y$ via the prediction. When it is wrong, at most $m-1$ labels remain. This yields Fano's inequality. For four equally likely classes and $p_e=0.1$, the observations must supply at least $2-h_2(0.1)-0.1\log_2 3\approx1.3725$ bits about the label.

## 5. Generalized entropy

For $\alpha>0$ and $\alpha\ne1$, **Rényi entropy** (Rényi 熵) is

$$
H_\alpha(X)=\frac{1}{1-\alpha}\log_2\sum_x p(x)^\alpha.
$$

The order determines how strongly common outcomes influence the measure. At $\alpha=1$, differentiating numerator and denominator gives the Shannon limit. For large $\alpha$, the largest mass dominates the sum.

| Order | Expression | Interpretation |
|---|---|---|
| $0$ by limit | $\log_2\#\operatorname{supp}(P)$ | Support size |
| $1$ by limit | $H(X)$ | Mean information |
| $2$ | $-\log_2\sum_xp(x)^2$ | Negative log probability of two independent draws agreeing |
| $\infty$ | $-\log_2\max_x p(x)$ | Min-entropy 最小熵 |

For the four-symbol source, $H_0=2$, $H_1=1.75$, $H_2=\log_2(32/11)\approx1.541$ and $H_\infty=1$. The ordering reflects increasing weight on A. A uniform distribution on the same four symbols gives two bits at every order.

### 5.1 The Shannon limit

Put $Z(\alpha)=\sum_i p_i^\alpha$ over the positive masses. Since $Z(1)=1$, both numerator and denominator in the Rényi expression vanish at unity. Differentiating gives

$$
\lim_{\alpha\to1}H_\alpha
=-\frac{Z'(1)}{\ln2}
=-\frac{\sum_i p_i\ln p_i}{\ln2}.
$$

For the opposite limit, let $p_*=\max_i p_i$ and let $m$ be the support size. The inequality $p_*^\alpha\le Z(\alpha)\le mp_*^\alpha$ bounds the difference from $-\log_2 p_*$ by terms tending to zero as $\alpha\to\infty$.

### 5.2 Effective number of outcomes

The quantity $2^{H_\alpha}$ converts a logarithmic measure to the size of a uniform distribution with the same entropy. In the four-symbol example, the Shannon effective size is approximately 3.364, while the order-two effective size is $32/11\approx2.909$. Neither quantity requires an integer value. They summarize concentration under different weightings of the masses.

## 6. Entropy rate of stochastic processes

For a stationary finite-alphabet process, define the **entropy rate** (熵率)

$$
h=\lim_{n\to\infty}\frac1nH(X_1,\ldots,X_n).
$$

By stationarity and conditioning, $a_n=H(X_n\mid X_1,\ldots,X_{n-1})$ is nonincreasing and bounded below by zero. The chain rule expresses block entropy per symbol as the average of $a_1,\ldots,a_n$. It has the same limit as $a_n$.

### 6.1 Stationary Markov sources

Let $P$ be the transition matrix and $\pi P=\pi$ the stationary distribution. The first-order Markov property gives

$$
h=-\sum_i\pi_i\sum_j P_{ij}\log_2 P_{ij}.
$$

For a binary chain switching with probability $r$ from either state and initialized uniformly, the marginal entropy remains one bit. The block entropy is $1+(n-1)h_2(r)$.

| Switch probability | Process | Entropy rate |
|---:|---|---:|
| 0 | Initial state retained | 0 |
| 0.1 | Persistent | 0.469 |
| 0.5 | Independent fair bits | 1 |
| 1 | Deterministic alternation after first bit | 0 |

A histogram discards ordering. Two sequences with equal marginal frequencies may have very different predictive structure.

### 6.2 Asymmetric stationary chains

Consider the transition matrix

$$
P=\begin{pmatrix}1-a&a\\ b&1-b\end{pmatrix},
\qquad a,b>0,\quad a,b\le1.
$$

Stationarity requires $\pi_0a=\pi_1b$, so $\pi=(b,a)/(a+b)$. Therefore

$$
h=\frac{b h_2(a)+a h_2(b)}{a+b},\qquad
H(X_t)=h_2\left(\frac a{a+b}\right).
$$

With $a=0.1,b=0.3$, the marginal distribution is $(0.75,0.25)$ and the rate is about 0.5721 bits per step. The difference of approximately 0.2392 bits is $I(X_t;X_{t-1})$. For this first-order process, earlier states convey no additional information once the most recent state is observed.

```python
from math import isclose, log2


def binary_entropy(p):
    if not 0 <= p <= 1:
        raise ValueError("A probability must lie in [0, 1].")
    return -sum(x * log2(x) for x in (p, 1 - p) if x)


a, b = 0.1, 0.3
stationary_one = a / (a + b)
rate = (1 - stationary_one) * binary_entropy(a) + stationary_one * binary_entropy(b)
assert isclose(rate, 0.572069, abs_tol=0.00001)
assert rate < binary_entropy(stationary_one)
```

### 6.3 A hidden-state observation process

For a latent state $S_t$ and finite observation $Y_t$, assume the observations are conditionally independent given the state path and the emission law depends only on $S_t$. Writing $Y_{1:t-1}$ for past observations, one-step prediction is a mixture,

$$
P(Y_t=y\mid Y_{1:t-1})=
\sum_s P(Y_t=y\mid S_t=s)P(S_t=s\mid Y_{1:t-1}).
$$

One first mixes the predictive distributions and then evaluates entropy. Averaging the entropies of the separate emission laws instead conditions on the state. The difference is $I(Y_t;S_t\mid Y_{1:t-1})$. This is the additional predictive information available if the hidden state were observed.

### 6.4 Entropy rate of a constrained source

For binary sequences with no adjacent ones, the number of admissible strings satisfies $a_n=a_{n-1}+a_{n-2}$. The characteristic roots of this recurrence give exponential growth rate $\varphi=(1+\sqrt5)/2$. A uniform selection among admissible length-$n$ strings therefore has

$$
\lim_{n\to\infty}\frac{\log_2 a_n}{n}=\log_2\varphi\approx0.6942.
$$

Every probability law supported on these strings has block entropy at most $\log_2 a_n$. The combinatorial growth rate gives an upper bound on the information rate even before transition probabilities have been specified.

## 7. Source coding

A binary prefix code assigns codeword lengths $\ell_i$ such that no codeword begins with another codeword. Each occupies a subtree of relative size $2^{-\ell_i}$. Disjointness gives Kraft's inequality $K=\sum_i2^{-\ell_i}\le1$.

For positive symbol probabilities define $q_i=2^{-\ell_i}/K$. Rearrangement gives

$$
\mathbb E[\ell]=H(P)+D_{\mathrm{KL}}(P\Vert Q)-\log_2 K\ge H(P).
$$

Choosing $\ell_i=\lceil-\log_2 p_i\rceil$ satisfies Kraft's inequality and yields $H(P)\le\mathbb E[\ell]<H(P)+1$. For independent blocks of length $n$, the upper gap per symbol falls below $1/n$.

**Example.** The code A → `0`, B → `10`, C → `110`, D → `111` is prefix-free. Its mean length is $1/2+2/4+3/8+3/8=1.75$ bits. These dyadic probabilities attain equality.

### 7.1 Constructing a Huffman code

Take symbol weights $0.4,0.3,0.2,0.1$. Merge the two smallest weights to form a subtree of mass 0.3. Merge that subtree with the original 0.3 and finally combine the resulting 0.6 with 0.4. The depths are $1,2,3,3$, giving mean length 1.9 bits. The entropy is approximately 1.8464 bits.

Each merge increases the depth of every leaf in the merged subtree by one. Its contribution to the final mean length is exactly the combined mass. This gives a simple calculation of the optimal expected length without constructing the full tree.

```python
from heapq import heapify, heappop, heappush
from math import isclose


def mean_huffman_length(weights):
    heap = list(weights)
    if not heap or any(w <= 0 for w in heap):
        raise ValueError("Expected positive weights.")
    total = sum(heap)
    heapify(heap)
    cost = 0
    while len(heap) > 1:
        merged = heappop(heap) + heappop(heap)
        cost += merged
        heappush(heap, merged)
    return cost / total


assert isclose(mean_huffman_length([4, 3, 2, 1]), 1.9)
```

The greedy step admits an exchange argument. In a full optimal binary tree two deepest sibling leaves can receive the two smallest weights without increasing cost. Contracting those siblings leaves a smaller optimal instance, since any improvement in the contracted tree would improve the original.

### 7.2 Typical sequences

For independent identically distributed symbols $X_i$ on a finite alphabet, the sample information per symbol is

$$
-\frac1n\log_2P(X_1,\ldots,X_n)
=\frac1n\sum_{i=1}^n -\log_2p(X_i).
$$

By the law of large numbers it converges in probability to $H(X)$. For any $\epsilon>0$ the typical set contains sequences with probabilities between $2^{-n(H+\epsilon)}$ and $2^{-n(H-\epsilon)}$. Its probability tends to one. Since the total mass cannot exceed one, it contains at most $2^{n(H+\epsilon)}$ sequences. Individual typical sequences can be extremely improbable even when their union carries nearly all probability mass.

## 8. Channel capacity

For a discrete memoryless channel with transition probabilities $W(y\mid x)$, the capacity in bits per use is

$$
C=\max_{P_X} I(X;Y).
$$

The channel coding theorem permits arbitrarily small average error probability at rates below capacity with sufficiently long blocks. Above capacity the error probability cannot converge to zero.

### 8.1 Binary symmetric channel

Let $Y=X\oplus Z$ for independent $Z\sim\operatorname{Bernoulli}(p)$. Then $H(Y\mid X)=h_2(p)$ and $H(Y)\le1$. Uniform input attains the bound, giving $C=1-h_2(p)$. At $p=1$ every bit flips deterministically and capacity returns to one.

### 8.2 Binary erasure channel

With probability $e$ the output is a distinct erasure symbol. Otherwise the input is reproduced. Since the erasure event is independent of the input, $H(X\mid Y)=eH(X)$, giving $C=1-e$.

### 8.3 An asymmetric channel

Suppose zero is transmitted exactly while one is erased to zero with probability $p$. Let $q=P(X=1)$. The probability of a one at the output is $q(1-p)$, giving

$$
I(q)=h_2(q(1-p))-q h_2(p).
$$

Differentiating and setting the result to zero for $0<p<1$ yields

$$
q^*=\frac{1}{(1-p)(1+2^{h_2(p)/(1-p)})}.
$$

For $p=1/2$, the maximizing input has $q^*=0.4$. Uniform input is optimal in the symmetric example because of symmetry. It is not a universal property of discrete channels.

### 8.4 Information per observation and per unit time

Capacity in bits per use presumes comparable channel uses. If a channel operates at a fixed rate $r$ independent uses per second, the corresponding rate is $rC$ bits per second. When symbol durations vary, maximizing bits per symbol and maximizing bits per unit time can produce different input distributions.

## 9. Numerical evaluation

```python
from math import isclose, log2


def entropy(probabilities):
    masses = tuple(probabilities)

    if any(p < 0 for p in masses) or not isclose(sum(masses), 1.0):
        raise ValueError("Expected a probability distribution.")

    return -sum(p * log2(p) for p in masses if p > 0)


source = (0.5, 0.25, 0.125, 0.125)
assert entropy(source) == 1.75

switch_probability = 0.1
rate = entropy((switch_probability, 1 - switch_probability))
assert isclose(rate, 0.4689955935892812)
```

Empirical entropy substitutes observed proportions for population probabilities. Finite samples can miss rare outcomes and underestimate entropy. For dependent observations, estimating the marginal distribution alone does not estimate the entropy rate.

## 10. Continuous distributions

### 10.1 Differential entropy and scale

For a density $f$ the differential entropy (微分熵) is $h(X)=-\int f(x)\log_2 f(x)\,dx$ whenever defined. A uniform variable on an interval of length $a$ has $h(X)=\log_2 a$, which is negative for $a<1$.

Under $Y=cX+d$ with $c\ne0$, the change of variables introduces a Jacobian $1/|c|$ in the density. Consequently $h(Y)=h(X)+\log_2|c|$. Absolute differential entropy depends on units.

### 10.2 Gaussian entropy

For $X\sim N(\mu,\sigma^2)$ the negative log density is a constant plus $(X-\mu)^2/(2\sigma^2\ln2)$. Taking expectations gives

$$
h(X)=\tfrac12\log_2(2\pi e\sigma^2).
$$

For any density with this mean and variance and finite entropy, expected negative log density under the matching Gaussian is the same constant because the quadratic term has the same expectation. Nonnegativity of relative entropy then shows the Gaussian maximizes differential entropy under the variance constraint.

### 10.3 Quantization

For equal bins of width $\Delta$ and a sufficiently regular density, the bin probabilities satisfy $p_i\approx f(x_i)\Delta$. Expanding the logarithm in discrete entropy gives the fine-resolution approximation $H(X_{\Delta})\approx h(X)+\log_2(1/\Delta)$. Halving the bin width adds approximately one bit. The approximation requires a convergent entropy integral and controlled tails.

## 11. Worked problems

**A redundant sensor.** If $Z$ is an exact duplicate of $Y$, how much information do the two sensors convey jointly about $X$? The chain rule gives $I(X;Y,Z)=I(X;Y)+I(X;Z\mid Y)$. Since $Z$ is known given $Y$, the last term vanishes. Counting both marginal information values would double-count the observation.

**Predictable alternation.** A process chooses the phase of an alternating binary sequence uniformly. Its length-$n$ support contains only two words. Its block entropy is one bit for all $n\ge1$, its entropy rate is zero and its one-symbol entropy is one. The first observation resolves all remaining uncertainty about the sequence.

**A change of units.** Converting a continuous duration from seconds to milliseconds increases differential entropy by $\log_2 1000$ bits. For a second variable $Y$, both $h(X)$ and $h(X\mid Y)$ shift by the same amount. The difference $I(X;Y)$ remains unchanged whenever both terms are finite.

## 12. Estimation from finite samples

### 12.1 The empirical distribution

For $n$ observations on a fixed alphabet of size $m$, let $N_i$ be the count of symbol $i$. The empirical mass is $\widehat p_i=N_i/n$. Substitution into the entropy functional gives the plug-in estimator

$$
\widehat H=-\sum_{i:N_i>0}\widehat p_i\log_2\widehat p_i
=\log_2n-\frac1n\sum_{i:N_i>0}N_i\log_2N_i.
$$

The second expression uses counts directly. Symbols absent from the sample contribute zero to the estimate even if their true masses are positive. For a known alphabet the empirical support size cannot exceed $\min(n,m)$, giving the deterministic upper bound $\widehat H\le\log_2\min(n,m)$.

### 12.2 The direction of the bias

For independent draws from a common distribution, $\mathbb E[\widehat p_i]=p_i$. Since entropy is concave,

$$
\mathbb E[H(\widehat P)]\le H(\mathbb E[\widehat P])=H(P).
$$

An unbiased estimator of each probability need not yield an unbiased estimator of a nonlinear functional of those probabilities. For two independent fair coin tosses the empirical entropy is zero for HH and TT, and one for HT and TH. Its expectation is therefore one half bit although the true entropy is one bit.

### 12.3 Leading correction for a fixed alphabet

Let $g(p)=-p\log_2p$. Its second derivative is $-1/(p\ln2)$. For a fixed support of $m$ strictly positive probabilities and large $n$, expand each term about $p_i$. The first-order term has mean zero and the variance of $\widehat p_i$ is $p_i(1-p_i)/n$. Hence

$$
\begin{aligned}
\mathbb E[\widehat H]
&\approx H(P)+\tfrac12\sum_i g''(p_i)\operatorname{Var}(\widehat p_i)\\
&=H(P)-\frac{m-1}{2n\ln2}.
\end{aligned}
$$

The Miller–Madow correction adds the estimated leading bias magnitude. In practical use the observed number of occupied categories often replaces the unknown support size. When many symbols remain unseen, the expansion around a positive mass can be unreliable and the correction cannot recover all missing support information.

### 12.4 Exact finite-sample expectation for a fair coin

For a binary sample, $K\sim\operatorname{Binomial}(n,1/2)$. Summing over $n+1$ possible counts computes the exact expected estimate without simulation.

```python
from math import comb, isclose, log2


def empirical_binary_entropy(successes, size):
    proportions = (successes / size, 1 - successes / size)
    return -sum(p * log2(p) for p in proportions if p)


def expected_coin_entropy(size):
    if size < 1:
        raise ValueError("A positive sample size is required.")
    return sum(
        comb(size, k) * empirical_binary_entropy(k, size)
        for k in range(size + 1)
    ) / 2**size


assert expected_coin_entropy(1) == 0
assert isclose(expected_coin_entropy(2), 0.5)
assert 0.99 < expected_coin_entropy(100) < 1
```

The calculation integrates over count uncertainty. Replacing the random count with its expectation before evaluating entropy would recover one bit for every sample size and miss the bias entirely.

### 12.5 Estimating a transition entropy

For observed states $x_1,\ldots,x_n$, define counts $N_{ij}$ of transitions $i\to j$ and row totals $N_i=\sum_j N_{ij}$. The conditional maximum likelihood estimate for a row with $N_i>0$ is $\widehat P_{ij}=N_{ij}/N_i$. A transition-weighted empirical conditional entropy is

$$
\widehat h_1=-\frac{1}{n-1}\sum_{i,j:N_{ij}>0}N_{ij}\log_2\frac{N_{ij}}{N_i}.
$$

Rows without outgoing observations have no empirical conditional distribution. They contribute no weight to this sum. With short paths, using empirical row frequencies and using the stationary distribution of a fitted transition matrix can give different estimates.

```python
from collections import Counter
from itertools import pairwise
from math import log2


def transition_entropy(states):
    if len(states) < 2:
        raise ValueError("At least one transition is required.")
    transitions = Counter(pairwise(states))
    outgoing = Counter(states[:-1])
    return -sum(
        count * log2(count / outgoing[source])
        for (source, target), count in transitions.items()
    ) / (len(states) - 1)


assert transition_entropy("01010101") == 0
assert transition_entropy("00110") == 1
```

The second path contains each binary transition once. A positive empirical conditional entropy can coexist with a deterministic higher-order rule, as the next example shows.

## 13. Memory, observation and prediction

### 13.1 Context length

Define $\eta_k=H(X_t\mid X_{t-k},\ldots,X_{t-1})$ for a stationary process and let $\eta_0=H(X_t)$. The contribution of one additional lag is

$$
\eta_k-\eta_{k+1}
=I(X_t;X_{t-k-1}\mid X_{t-k},\ldots,X_{t-1}).
$$

This follows directly from the conditional entropy definition. Each increment is nonnegative. For a process of Markov order $r$, the population curve is constant for $k\ge r$. An empirical curve may continue falling because longer contexts subdivide a limited number of observations.

### 13.2 A periodic process with hidden phase

Take the infinite periodic string 00110011… and select its initial phase uniformly from the four offsets. The resulting process is stationary. Single symbols are balanced and all four adjacent pairs occur with probability one quarter. Thus $\eta_0=\eta_1=1$.

The next bit after 00 is 1, after 01 is 1, after 11 is 0 and after 10 is 0. Two preceding bits identify the phase. Consequently $\eta_2=0$ and the entropy rate is zero. The sequence has no one-step mutual information but is completely predictable with an additional observation.

The first two observed bits identify one of four phases, so every block of length at least two has entropy exactly two bits. Averaging over the block length gives the same zero limiting rate.

### 13.3 Expected log score of a forecasting model

Let $\mathcal H_t$ denote the observed past. Write $P_t$ for the true conditional law of the next outcome and $Q_t$ for a forecast based on the same history. Conditional on $\mathcal H_t$, the expected logarithmic score satisfies

$$
\mathbb E[-\log_2Q_t(X_{t+1})\mid\mathcal H_t]
=H(P_t)+D_{\mathrm{KL}}(P_t\Vert Q_t).
$$

Averaging over histories separates unavoidable uncertainty under the observation model from discrepancy in the predictive distribution. An empirical score on held-out observations estimates their sum. Knowing only that score does not identify either component separately.

If one model receives additional information, the first term can change too. Comparing forecasts fairly therefore requires recording the prediction origin and the information available at that time.

### 13.4 Conditional information and model comparison

For label $Y$, existing features $X$ and new feature $Z$, the ideal expected log-loss reduction from observing $Z$ is $I(Y;Z\mid X)$. This follows by comparing $H(Y\mid X)$ with $H(Y\mid X,Z)$.

A fitted model may perform worse after a feature is added because estimation error, regularization and model restrictions affect the divergence term. Nonnegative conditional mutual information describes population information under the true distributions. It does not imply monotone improvement of every finite-sample prediction pipeline.

## 14. Continuous information and Gaussian models

### 14.1 Multivariate normal entropy

For a $d$-dimensional Gaussian with nonsingular covariance $\Sigma$, the negative log density contains the quadratic form $(X-\mu)^\top\Sigma^{-1}(X-\mu)$. By cyclicity of the trace its expectation is

$$
\operatorname{tr}\left(\Sigma^{-1}\mathbb E[(X-\mu)(X-\mu)^\top]\right)=d.
$$

Combining with the normalization factor yields

$$
h(X)=\tfrac12\log_2\left((2\pi e)^d\det\Sigma\right).
$$

The determinant is the product of covariance eigenvalues. An orthogonal change of coordinates preserves this quantity. A singular Gaussian lies in a lower-dimensional affine subspace and lacks a full-dimensional density, so the formula requires a different reference space.

### 14.2 Gaussian mutual information

For a bivariate Gaussian with correlation $\rho$ and positive marginal variances, $\det\Sigma=\sigma_X^2\sigma_Y^2(1-\rho^2)$. Substituting the joint and marginal entropies cancels the two scale factors,

$$
I(X;Y)=-\tfrac12\log_2(1-\rho^2),\qquad |\rho|<1.
$$

For $\rho=0.8$ the mutual information is approximately 0.737 bits. Changing the sign of the correlation leaves the value unchanged. Outside the jointly Gaussian family, correlation alone generally does not determine mutual information.

### 14.3 Additive Gaussian noise

Consider $Y=X+Z$ with independent $Z\sim N(0,\sigma^2)$ and $\mathbb E[X^2]\le P$. Conditioning on $X$ translates the noise distribution, so $h(Y\mid X)=h(Z)$. Since $\operatorname{Var}(Y)\le P+\sigma^2$, Gaussian maximal entropy yields

$$
I(X;Y)\le\tfrac12\log_2\left(1+\frac{P}{\sigma^2}\right).
$$

A centred Gaussian input with variance $P$ attains the bound. The resulting expression is the capacity per real channel use under this average-power constraint. At a signal-to-noise ratio of three it gives one bit per use. A bandwidth or sampling model is required to convert this to a rate per second.

## 15. Connections and references

- [Stochastic processes](https://github.com/mirabelleding/MI77-Inventorium/blob/main/notes_archives/sci/stochastic_processes.md) develops transition matrices and conditional dependence.
- [Discrete mathematics and computation](Discrete-Mathematics-and-Computation.md) treats error-correcting codes.
- [MIT 6.441, Information Theory](https://ocw.mit.edu/courses/6-441-information-theory-spring-2016/pages/lecture-notes/) covers information measures, source coding and channel coding.
- [Cover and Thomas, Elements of Information Theory](https://doi.org/10.1002/047174882X), chapters 2, 4, 5 and 7.
- [Calculus and mathematical methods](https://github.com/mirabelleding/MI77-Inventorium/blob/main/notes_archives/sci/calculus.md) — differentiation, concavity and limits.
