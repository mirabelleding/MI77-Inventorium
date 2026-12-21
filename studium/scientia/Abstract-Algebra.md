# Abstract Algebra

Sets, structure-preserving mappings, permutations, groups, rings, fields, vector spaces and Boolean algebras.

## Contents

1. [Sets, relations and mappings](#1-sets-relations-and-mappings)
2. [Binary operations and groups](#2-binary-operations-and-groups)
3. [Permutations and group actions](#3-permutations-and-group-actions)
4. [Homomorphisms and isomorphisms](#4-homomorphisms-and-isomorphisms)
5. [Rings and polynomial arithmetic](#5-rings-and-polynomial-arithmetic)
6. [Fields and finite extensions](#6-fields-and-finite-extensions)
7. [Linear transformations](#7-linear-transformations)
8. [Boolean algebra](#8-boolean-algebra)
9. [Worked problems](#9-worked-problems)
10. [Structural properties of finite fields](#10-structural-properties-of-finite-fields)
11. [Linear representations and invariant subspaces](#11-linear-representations-and-invariant-subspaces)
12. [Polynomial interpolation and linear operators](#12-polynomial-interpolation-and-linear-operators)
13. [Connections and references](#13-connections-and-references)

## 1. Sets, relations and mappings

### 1.1 Sets and cardinality

A **set** (集合) is determined by its elements. A **mapping** (映射) $f:A\to B$ assigns each $a\in A$ exactly one element of $B$. Its image $f(A)$ may be a proper subset of its codomain $B$.

| Property | Condition | Consequence for finite sets |
|---|---|---|
| Injective 单射 | $f(x)=f(y)\Rightarrow x=y$ | $\#A\le\#B$ |
| Surjective 满射 | Every $b$ has a preimage | $\#A\ge\#B$ |
| Bijective 双射 | Each $b$ has exactly one preimage | $\#A=\#B$ |

Two sets have the same **cardinality** (基数) when a bijection exists between them. For finite sets of equal size, injectivity implies surjectivity by counting. The map $n\mapsto n+1$ on $\mathbb N_0$ shows why finiteness matters.

**Counting maps.** If $\#A=m$ and $\#B=n$, there are $n^m$ functions, since each input has $n$ choices. For injections, successive inputs have one fewer choice, giving $n!/(n-m)!$ when $m\le n$. At $m=n$, the count becomes $n!$.

### 1.2 Relations and partitions

A binary relation on $A$ is a subset of $A\times A$. An **equivalence relation** (等价关系) is reflexive, symmetric and transitive. Define $[a]=\{x:x\sim a\}$. If $[a]$ and $[b]$ intersect at $x$, then $a\sim x\sim b$, so every element related to $a$ is related to $b$. The classes are identical or disjoint.

**Example.** Congruence modulo 3 partitions the integers into $[0],[1],[2]$. Defining $[a]+[b]=[a+b]$ requires independence of representatives. Replacing $a,b$ by $a+3s,b+3t$ changes the sum by $3(s+t)$, preserving its class. This is the essential check in constructing a quotient.

### 1.3 Images, preimages and inverse functions

For $f:A\to B$, distinguish the image of $U\subseteq A$ from the preimage of $V\subseteq B$,

$$
f(U)=\{f(x):x\in U\},\qquad
f^{-1}(V)=\{x\in A:f(x)\in V\}.
$$

A preimage exists for every subset of the codomain. It may be empty or contain several elements. An inverse function on all of $B$ requires bijectivity.

Consider $f(x)=x^2$ on $\mathbb R$. Then $f^{-1}([1,4])=[-2,-1]\cup[1,2]$. Restricting the domain and codomain to $[0,\infty)$ makes the function bijective. Its inverse is the nonnegative square root.

**Why intersections behave differently.** For any $U,V\subseteq A$,

$$
f(U\cap V)\subseteq f(U)\cap f(V).
$$

Equality can fail because the two images may contain the same output through different inputs. Take $U=\{-1\}$ and $V=\{1\}$. The left side is empty, while the right side is $\{1\}$. Equality for every pair of subsets characterizes injectivity. Preimages preserve intersections without any injectivity assumption, as membership on both sides reduces to the same two conditions on $f(x)$.

### 1.4 Factoring a mapping through a partition

Define $x\sim y$ whenever $f(x)=f(y)$. Each nonempty preimage of a singleton is one class, called a fibre (纤维). The map factors into three stages,

$$
A\xrightarrow{q} A/{\sim}
\xrightarrow{\bar f} f(A)
\xrightarrow{\iota} B,
\qquad \bar f([x])=f(x).
$$

The quotient map $q$ is surjective, $\bar f$ is bijective and the inclusion $\iota$ is injective. This observation precedes the algebraic isomorphism theorems. Once operations are introduced, one must additionally establish that they descend to the quotient.

## 2. Binary operations and groups

### 2.1 Algebraic structure

A binary operation $*:G\times G\to G$ is closed by its type. A **group** (群) satisfies

$$
(a*b)*c=a*(b*c),\qquad e*a=a*e=a,\qquad a*a^{-1}=a^{-1}*a=e.
$$

The identity (单位元) is common to all elements. Each element has its own inverse (逆元). If $a*b=b*a$ for all pairs, the group is **abelian** (交换群).

| Structure | Requirements |
|---|---|
| Semigroup 半群 | Associativity |
| Monoid 幺半群 | Associativity and identity |
| Group 群 | Monoid with inverses |
| Abelian group 交换群 | Commutative group |

Finite strings under concatenation form a monoid with empty identity. A nonempty string has no inverse because lengths add. The integers under addition form an abelian group with inverse $-a$.

### 2.2 Cancellation and reversal

If $ab=ac$, left multiplication by $a^{-1}$ yields $b=c$. In a noncommutative group the side matters. The inverse of a product follows from

$$
(ab)(b^{-1}a^{-1})=a(bb^{-1})a^{-1}=e.
$$

Thus $(ab)^{-1}=b^{-1}a^{-1}$. With function composition the rightmost mapping acts first.

### 2.3 Subgroups and cyclic groups

A nonempty $H\subseteq G$ is a **subgroup** (子群) if $ab^{-1}\in H$ for all $a,b\in H$. Taking $a=b$ gives the identity. Taking $a=e$ gives inverses. Applying the criterion to $a$ and $b^{-1}$ gives products.

The subgroup generated by $g$ is $\langle g\rangle=\{g^k:k\in\mathbb Z\}$. The **order** (阶) of $g$ is the least positive $k$ with $g^k=e$, or infinity when none exists.

In the additive group $\mathbb Z/12\mathbb Z$, successive multiples of 8 are $0,8,4,0$. The subgroup has order 3. In general $ka\equiv0\pmod n$ first occurs at $k=n/\gcd(a,n)$.

### 2.4 Cosets and Lagrange's theorem

A left coset (左陪集) is $gH=\{gh:h\in H\}$. Each coset has the size of $H$ by cancellation. The relation $a^{-1}b\in H$ partitions $G$ into these cosets. For finite $G$,

$$
\boxed{|G|=[G:H]|H|}.
$$

Here $[G:H]$ counts the distinct cosets. Taking $H=\langle g\rangle$ shows that every element order divides the group order.

### 2.5 Subgroup lattices

In $\mathbb Z/12\mathbb Z$, each subgroup has the form $\langle d\rangle$ for a divisor $d$ of 12. The smallest positive representative of a nontrivial subgroup generates it. Indeed, dividing another representative by this smallest one leaves a remainder in the subgroup, which by minimality must vanish. Applying the same argument to 12 proves divisibility.

| Generator | Elements | Order |
|---|---|---:|
| 1 | All residues | 12 |
| 2 | 0, 2, 4, 6, 8, 10 | 6 |
| 3 | 0, 3, 6, 9 | 4 |
| 4 | 0, 4, 8 | 3 |
| 6 | 0, 6 | 2 |
| 12 | 0 | 1 |

Inclusion reverses divisibility. Multiples of four form a subset of the multiples of two. The intersection of the subgroups generated by two and three consists of the multiples of six. Their union is not a subgroup because it contains 2 and 3 yet excludes 5.

### 2.6 Direct products

For groups $G,H$, define the product coordinatewise. The inverse of $(g,h)$ is $(g^{-1},h^{-1})$. For finite component orders $r,s$, the first return to the identity occurs at $\operatorname{lcm}(r,s)$ because a return requires both exponents to be multiples of their respective orders.

Thus $(1,1)$ generates $\mathbb Z_2\times\mathbb Z_3$, whose six elements may be traversed by successive addition of the same pair. It cannot generate $\mathbb Z_2\times\mathbb Z_4$, where all element orders divide four.

```python
from math import lcm


def product_orbit(first_modulus, second_modulus):
    return [
        (step % first_modulus, step % second_modulus)
        for step in range(lcm(first_modulus, second_modulus))
    ]


assert len(set(product_orbit(2, 3))) == 6
assert len(set(product_orbit(2, 4))) == 4
```

## 3. Permutations and group actions

### 3.1 Cycle decomposition

A permutation (置换) of $A$ is a bijection $A\to A$. All permutations of $n$ labelled objects form the symmetric group $S_n$ under composition.

The cycle $(1\ 3\ 2)$ sends $1\to3\to2\to1$. Following each unvisited element until it returns to its starting point decomposes a permutation into disjoint cycles. Disjoint cycles commute because they move disjoint subsets.

For $\sigma=(1\ 3\ 2)(4\ 5)$, the two cycles return simultaneously after $\operatorname{lcm}(3,2)=6$ applications. The order of a general permutation is the least common multiple of its cycle lengths.

**Noncommutativity.** For $p=(1\ 2)$ and $q=(2\ 3)$, $pq(1)=2$ while $qp(1)=3$. Both factors are self-inverse, yet their product has order 3.

### 3.2 Orbits and stabilizers

A group action (群作用) associates $g\in G$ with a transformation of $X$ satisfying $e\cdot x=x$ and $(gh)\cdot x=g\cdot(h\cdot x)$. Define

$$
Gx=\{g\cdot x:g\in G\},\qquad G_x=\{g:g\cdot x=x\}.
$$

The **orbit** (轨道) records reachable points. The **stabilizer** (稳定子) records transformations fixing a point. Since $gx=hx$ exactly when $h^{-1}g\in G_x$, points in the orbit correspond to cosets of $G_x$. For finite groups,

$$
|Gx|=|G|/|G_x|.
$$

**Example.** A square has eight symmetries. A vertex has four possible images and two symmetries fixing it. The centre has a single image and all eight symmetries fix it.

### 3.3 Counting inequivalent configurations

Count pairs $(g,x)$ satisfying $gx=x$. Summing over $g$ gives the total number of fixed points across transformations. Summing over each orbit gives $|G|$ per orbit by the preceding identity. Burnside's lemma follows,

$$
|X/G|=\frac1{|G|}\sum_{g\in G}|\operatorname{Fix}(g)|.
$$

For binary colourings of four square vertices under rotations alone, the fixed counts are $16,2,4,2$. Thus 16 labelled colourings yield six rotational equivalence classes.

```python
from itertools import product

colourings = list(product((0, 1), repeat=4))
representatives = {
    min(bits[k:] + bits[:k] for k in range(4))
    for bits in colourings
}
assert len(representatives) == 6
```

### 3.4 Reflections and rotations

Number the vertices of a square $0,1,2,3$ around its perimeter. Let $r(i)=i+1$ and $s(i)=-i$, with arithmetic modulo four. A reflection reverses the direction of a subsequent rotation,

$$
srs(i)=s(-i+1)=i-1=r^{-1}(i).
$$

The relations $r^4=s^2=e$ and $sr=r^{-1}s$ reduce every product to $r^k$ or $r^ks$ with $0\le k<4$. These eight transformations are distinct. The image of vertex zero determines $k$, and the image of vertex one distinguishes the two orientations.

Return to the colourings in Section 3.3. Two reflections fix opposite vertices and interchange the other two. Each leaves three independent colour choices, giving eight fixed colourings. The remaining two reflections interchange two pairs, giving four fixed colourings each. With $q$ colours the orbit count is therefore

$$
\frac{q^4+2q+q^2+2q^3+2q^2}{8}.
$$

For $q=2$, the answer remains six. For $q=3$, rotations alone give 24 classes, while including reflections gives 21. Adding symmetries does not necessarily reduce the count strictly.

### 3.5 Faithful actions

An action determines a homomorphism $G\to S_X$ sending $g$ to the permutation $x\mapsto gx$. Its kernel is the intersection of all point stabilizers. An action is **faithful** (忠实作用) precisely when the kernel contains only the identity.

The action of the square's symmetries on its vertices is faithful. The action on its two diagonals is not. A half-turn fixes both diagonals as sets despite moving every vertex. The distinction depends on the objects chosen for observation.

## 4. Homomorphisms and isomorphisms

A **homomorphism** (同态) $\phi:G\to H$ preserves products. Its kernel and image are

$$
\ker\phi=\{g:\phi(g)=e_H\},\qquad
\operatorname{im}\phi=\{\phi(g):g\in G\}.
$$

Since $\phi(a)=\phi(b)$ exactly when $b^{-1}a\in\ker\phi$, the kernel determines which inputs become indistinguishable. The kernel is normal (正规), because $\phi(gkg^{-1})=e_H$ for every kernel element $k$.

A bijective homomorphism is an **isomorphism** (同构). The first isomorphism theorem identifies the quotient with the image,

$$
G/\ker\phi\cong\operatorname{im}\phi.
$$

**Example.** The sign homomorphism on $S_3$ sends even permutations to $+1$ and odd permutations to $-1$. Its kernel is the alternating group $A_3$, so $S_3/A_3\cong\{+1,-1\}$ under multiplication.

Equal cardinality alone is insufficient. The cyclic group of order four contains an element of order four. Every nonidentity element of $\mathbb Z_2\times\mathbb Z_2$ has order two. Isomorphisms preserve element orders.

### 4.1 Why normality is necessary

To multiply cosets by $(aH)(bH)=abH$, replacing $a$ by $ah$ must leave the result unchanged. Rewrite

$$
ahbH=ab(b^{-1}hb)H.
$$

The equality with $abH$ holds for every $b$ and $h\in H$ precisely when conjugation by each group element preserves $H$. This is the normal subgroup condition. All subgroups of an abelian group are normal.

In $S_3$, let $H=\{e,(1\ 2)\}$. Conjugation by $(2\ 3)$ sends $(1\ 2)$ to $(1\ 3)$, outside $H$. The left cosets still partition the group, but multiplication by representatives is ambiguous.

### 4.2 A geometric quotient

The map $t\mapsto(\cos t,\sin t)$ from the real additive group to the unit circle becomes a homomorphism when circle multiplication is defined by complex multiplication. The angle addition formulas establish preservation of the operation. All integer multiples of a full turn form the kernel $2\pi\mathbb Z$. Hence

$$
\mathbb R/(2\pi\mathbb Z)\cong S^1.
$$

A periodic quantity has many numerical representatives. For example $-\pi/2$ and $3\pi/2$ describe the same direction. A discontinuity in a chosen angle coordinate need not represent a discontinuity of the underlying point on the circle.

## 5. Rings and polynomial arithmetic

A **ring** (环) has an abelian additive group and associative multiplication distributing over addition. We assume a multiplicative identity. Multiplication need not commute, as square matrices demonstrate.

A **unit** has a multiplicative inverse. A nonzero element $a$ is a zero divisor if it multiplies some nonzero element to zero on either side. In $\mathbb Z/6\mathbb Z$, $2\cdot3=0$, so multiplication by 2 cannot be cancelled.

### 5.1 Ideals and quotients

An ideal (理想) $I$ is an additive subgroup closed under multiplication on either side by arbitrary ring elements. If $a'=a+i$ and $b'=b+j$ with $i,j\in I$, then $a'b'-ab=aj+ib+ij\in I$. This makes multiplication well-defined on the quotient ring $R/I$.

### 5.2 Polynomial rings

For a field $F$, each nonzero $g\in F[x]$ admits division with remainder,

$$
f=qg+r,\qquad r=0\text{ or }\deg r<\deg g.
$$

In $F[x]/(g)$ every class has a unique representative of degree below $\deg g$. Uniqueness follows because a nonzero multiple of $g$ cannot have smaller degree. If $g$ is irreducible, every nonzero representative is coprime to $g$. Bézout's identity then gives $uf+vg=1$, so $[u][f]=[1]$.

### 5.3 Evaluation and the factor theorem

For fixed $a\in F$, evaluation $E_a(f)=f(a)$ preserves sums and products. Divide $f$ by $x-a$ to obtain $f(x)=(x-a)q(x)+r$. Here the remainder is constant. Substitution of $a$ gives $r=f(a)$, proving

$$
f(a)=0\iff (x-a)\mid f(x).
$$

Repeating the argument at distinct roots shows that a nonzero polynomial of degree $d$ over a field has at most $d$ distinct roots. The step removing a root uses cancellation of a nonzero factor. Over the ring modulo eight, the degree-two polynomial $x^2-1$ vanishes at all four odd residues.

### 5.4 Formal polynomials and polynomial functions

In $\mathbb F_2[x]$, $x^2+x$ is a nonzero polynomial. Evaluated on either field element, it gives zero. Equality of functions on a finite domain can therefore be weaker than equality of coefficient sequences.

For degree below $q$ over $\mathbb F_q$, two polynomials agreeing at all field elements must be equal. Their difference has at least $q$ roots and degree below $q$ unless it vanishes identically. This observation provides the uniqueness argument behind polynomial interpolation.

## 6. Fields and finite extensions

### 6.1 Field structure

A **field** (域) is a commutative ring with $0\ne1$ whose nonzero elements form a multiplicative group. The characteristic (特征) is the least positive $p$ satisfying $p\cdot1=0$, or zero if none exists. Positive characteristic must be prime, since a composite characteristic would give two nonzero factors with zero product.

A finite field contains a copy of $\mathbb F_p$. As a finite-dimensional vector space over this prime field, it has $p^m$ elements for some dimension $m$. Conversely, a field of each prime-power order exists and is unique up to isomorphism.

### 6.2 A four-element field

Over $\mathbb F_2$, the polynomial $x^2+x+1$ has no root. Since its degree is two it is irreducible. Write $\alpha=[x]$ in the quotient. Then

$$
\mathbb F_4=\{0,1,\alpha,1+\alpha\},
\qquad \alpha^2=1+\alpha,\qquad
\alpha(1+\alpha)=1.
$$

The last equality uses $\alpha+\alpha=0$. In contrast, the residue ring modulo four has $2^2=0$. Four labels can therefore support quite different arithmetic.

### 6.3 Extension degree

A field extension (域扩张) $E/F$ treats $E$ as a vector space over $F$. Its dimension is $[E:F]$. For finite extensions $F\subseteq E\subseteq L$, multiplying basis elements from the two stages yields a basis of $L$ over $F$. Hence $[L:F]=[L:E][E:F]$.

### 6.4 Coordinates in a quadratic extension

Write $u=a+b\alpha$ and $v=c+d\alpha$ in the basis from Section 6.2. Distributivity followed by $\alpha^2=1+\alpha$ gives

$$
uv=(ac+bd)+(ad+bc+bd)\alpha.
$$

All coefficients lie in $\mathbb F_2$. Addition is coordinatewise. Multiplication also mixes coordinates. For example $(1+\alpha)^2=\alpha$ and $(1+\alpha)\alpha=1$.

```python
from itertools import product

elements = list(product((0, 1), repeat=2))


def multiply(left, right):
    a, b = left
    c, d = right
    return ((a*c + b*d) % 2, (a*d + b*c + b*d) % 2)


for element in elements[1:]:
    assert {multiply(element, x) for x in elements} == set(elements)

for a, b, c in product(elements, repeat=3):
    assert multiply(multiply(a, b), c) == multiply(a, multiply(b, c))
```

The first check enumerates multiplication by each nonzero element. The second covers the 64 ordered triples of this field. They verify specific identities for this representation. The quotient construction supplies the general argument.

## 7. Linear transformations

For a linear transformation $T:V\to W$ over $F$, linearity means $T(au+bv)=aT(u)+bT(v)$. Extend a basis of $\ker T$ to a basis of $V$. Images of the added vectors form a basis of the image. Thus for finite-dimensional $V$,

$$
\dim V=\dim\ker T+\dim\operatorname{im}T.
$$

**Example — the scalar field matters.** Let

$$
A=\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
$$

Over $\mathbb R$ its determinant is $-2$, giving rank two. Over $\mathbb F_2$, $-1=1$, both rows coincide and the rank is one. The kernel is spanned by $(1,1)^\top$.

**Example — multiplication as a matrix.** In the basis $(1,\alpha)$ of $\mathbb F_4$, multiplication by $\alpha$ sends $1$ to $\alpha$ and $\alpha$ to $1+\alpha$. Their coordinate columns give

$$
M_\alpha=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
M_\alpha^2+M_\alpha+I=0
$$

over $\mathbb F_2$. The matrix inherits the polynomial relation of the field element.

### 7.1 Coordinates and a change of basis

Suppose $P$ has as columns the coordinates of a new basis in an old basis. Coordinates satisfy $x_{old}=Px_{new}$. Applying $T$ in either system gives $A_{old}P=PA_{new}$, hence

$$
A_{new}=P^{-1}A_{old}P.
$$

For $T(x,y)=(y,x)$ over $\mathbb R$, the vectors $(1,1)$ and $(1,-1)$ form an eigenbasis. The matrix becomes diagonal with entries 1 and $-1$. Over $\mathbb F_2$ these vectors coincide. The transformation still squares to the identity, but it has only one independent eigenvector.

### 7.2 Counting solutions by dimension

For a linear map $A:\mathbb F_q^n\to\mathbb F_q^m$ of rank $r$, every attainable right-hand side $b$ has exactly $q^{n-r}$ preimages. Fixing a particular solution $x_0$ gives

$$
Ax=b\iff A(x-x_0)=0\iff x\in x_0+\ker A.
$$

Each free coordinate in a kernel basis independently takes $q$ values. For the rank-one binary matrix above, there are two attainable outputs, each with two preimages. The remaining two possible outputs have none.

## 8. Boolean algebra

A Boolean algebra (布尔代数) is a complemented distributive lattice with least and greatest elements. The power set of a universe carries union, intersection and complement. Characteristic functions identify these operations with OR, AND and NOT.

| Operation | Set form | Polynomial over $\mathbb F_2$ |
|---|---|---|
| AND | $A\cap B$ | $xy$ |
| XOR | $A\triangle B$ | $x+y$ |
| OR | $A\cup B$ | $x+y+xy$ |
| NOT | $A^c$ | $1+x$ |

The distinction between OR and XOR appears at $(1,1)$. OR is idempotent, $x\lor x=x$, whereas $x+x=0$ in characteristic two. De Morgan's law $\neg(x\land y)=\neg x\lor\neg y$ corresponds to $(A\cap B)^c=A^c\cup B^c$.

### 8.1 Boolean functions and multilinear polynomials

Because $x^2=x$ on binary inputs, powers can be reduced coordinatewise. For two inputs, every Boolean function can be written uniquely over $\mathbb F_2$ as

$$
f(x,y)=a+bx+cy+dxy.
$$

Evaluation at $(0,0)$ gives $a=f(0,0)$. Evaluation at $(1,0)$ and $(0,1)$ gives $b=f(1,0)+a$ and $c=f(0,1)+a$. Finally $d=f(1,1)+a+b+c$. The four values determine all four coefficients.

### 8.2 Duality and absorption

The absorption identities $x\land(x\lor y)=x$ and $x\lor(x\land y)=x$ are dual under interchange of meet and join. For sets, any element belonging to $A$ already belongs to $A\cup B$, so intersecting the latter with $A$ leaves exactly $A$. The same reasoning establishes the dual form by reversing inclusion.

## 9. Worked problems

### 9.1 A map that preserves one operation

**Problem.** Does squaring define a homomorphism on every group?

**Solution.** The required equality $(ab)^2=a^2b^2$ expands to $abab=aabb$. Cancelling the leftmost $a$ and rightmost $b$ gives $ba=ab$. Hence squaring is a homomorphism on the whole group precisely when the group is abelian. The proof also shows why checking powers of one element cannot decide the question.

### 9.2 An interpolation problem

**Problem.** Determine a polynomial of degree at most two taking values 1, 2 and 0 at 0, 1 and 2 respectively in $\mathbb F_5$.

**Solution.** Write $f(x)=a+bx+cx^2$. The first value gives $a=1$. The remaining equations are $b+c=1$ and $2b+4c=4$. Subtracting twice the first equation from the second gives $2c=2$, hence $c=1$ and $b=0$. Thus $f(x)=1+x^2$. Uniqueness follows from the root bound.

### 9.3 When is a projection invertible?

**Problem.** A linear map $P:V\to V$ satisfies $P^2=P$. Describe its image and kernel.

**Solution.** Every $v$ decomposes as $Pv+(v-Pv)$. The first term belongs to the image. The second belongs to the kernel because $P(v-Pv)=0$. An image vector $w=Pu$ satisfies $Pw=w$, so an image vector in the kernel must be zero. Hence $V=\operatorname{im}P\oplus\ker P$. An invertible projection must equal the identity.

## 10. Structural properties of finite fields

### 10.1 Why the characteristic is prime

For a field $F$, the homomorphism $\eta:\mathbb Z\to F$ sends $n$ to $n\cdot1_F$. Its kernel is an ideal of the integers. If the kernel is trivial, the field contains infinitely many distinct images of integers and has characteristic zero.

In a finite field some positive integer maps to zero. Let $p$ be the smallest such integer. If $p=ab$ with $1<a,b<p$, then $\eta(a)$ and $\eta(b)$ are nonzero while their product is $\eta(p)=0$. Multiplying by the inverse of $\eta(a)$ gives $\eta(b)=0$, contradicting minimality. Thus $p$ is prime.

The image of $\eta$ is a copy of $\mathbb F_p$. A basis of $F$ over this subfield gives a unique coordinate representation. With $m$ basis elements and $p$ possible coefficients per element, $|F|=p^m$. This establishes the necessity of prime-power cardinality. Existence requires a separate construction.

### 10.2 The Frobenius map

In characteristic $p$, the binomial coefficients $\binom pk$ vanish in the field for $0<k<p$. The binomial theorem therefore reduces to

$$
(a+b)^p=a^p+b^p.
$$

The mapping $\Phi(x)=x^p$ preserves addition, multiplication and the identity. If $\Phi(a)=\Phi(b)$, then $(a-b)^p=0$ and hence $a=b$. In a finite field, injectivity implies surjectivity. The resulting field automorphism (域自同构) is called the Frobenius automorphism.

For $\mathbb F_4$ the map is squaring. It fixes zero and one and exchanges $\alpha$ and $1+\alpha$. Its square is the identity. Thus a nonlinear-looking polynomial operation over the extension is linear when viewed over the prime field.

### 10.3 A polynomial characterizing the field

The nonzero elements of a field with $q$ elements form a group of order $q-1$. Lagrange's theorem gives $a^{q-1}=1$ for nonzero $a$. Including zero yields $a^q=a$ for every field element.

The monic polynomial $x^q-x$ of degree $q$ has exactly these $q$ distinct roots. Consequently,

$$
x^q-x=\prod_{a\in\mathbb F_q}(x-a).
$$

This also clarifies the distinction between formal polynomials and the functions they induce. Two polynomials agree on the entire field if and only if their difference is divisible by $x^q-x$. Polynomial division supplies a unique representative of degree less than $q$ for every polynomial function.

### 10.4 Existence through a splitting field

Let $q=p^m$ and take a splitting field of $f(x)=x^q-x$ over $\mathbb F_p$. A splitting field is a field extension in which a polynomial factors completely into linear factors. The formal derivative is $f'(x)=-1$ because $q$ vanishes in characteristic $p$. No root is repeated, so there are $q$ distinct roots.

Let $S$ denote the set of roots. Repeated application of the Frobenius identity gives

$$
(a-b)^q=a^q-b^q=a-b,
\qquad (ab)^q=a^qb^q=ab
$$

for $a,b\in S$. If $a\ne0$, then $(a^{-1})^q=(a^q)^{-1}=a^{-1}$. The roots contain zero and one and are closed under subtraction, multiplication and nonzero inversion. Thus $S$ itself is a field of cardinality $q$.

This argument assumes the splitting-field existence theorem. Together with uniqueness of splitting fields up to isomorphism, it explains why different concrete constructions of a field of order $q$ have the same abstract structure.

### 10.5 Trace and norm in the quadratic example

For $u\in\mathbb F_4$, define $\operatorname{Tr}(u)=u+u^2$ and $N(u)=u\cdot u^2$. Squaring either expression leaves it unchanged because $u^4=u$. The fixed elements under squaring are exactly zero and one, so the results lie in $\mathbb F_2$.

| $u$ | $u^2$ | Trace | Norm |
|---|---|---:|---:|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| $\alpha$ | $1+\alpha$ | 1 | 1 |
| $1+\alpha$ | $\alpha$ | 1 | 1 |

The trace preserves addition, while the norm preserves multiplication. Trace and determinant of the multiplication matrix from Section 7 reproduce these values for $u=\alpha$. They connect field arithmetic to the invariants of a linear operator.

## 11. Linear representations and invariant subspaces

### 11.1 Representing a permutation by a matrix

A permutation $\sigma$ on $n$ labels induces a linear operator $P_\sigma$ by sending the basis vector $e_i$ to $e_{\sigma(i)}$. Acting on each basis vector gives

$$
P_\sigma P_\tau e_i=e_{\sigma(\tau(i))}.
$$

Thus $P_\sigma P_\tau=P_{\sigma\circ\tau}$. Every column and every row has precisely one nonzero entry, equal to one. Over the reals the columns are orthonormal and $P_\sigma^{-1}=P_\sigma^\top$.

The coordinate convention matters. If the object initially at position $i$ moves to $\sigma(i)$, the output coordinate at $j$ is the old coordinate at $\sigma^{-1}(j)$. Reading the permutation directly as an array of source indices reverses the direction.

```python
def move_coordinates(values, destinations):
    if sorted(destinations) != list(range(len(values))):
        raise ValueError("Destinations must form a permutation.")
    result = [None] * len(values)
    for source, target in enumerate(destinations):
        result[target] = values[source]
    return result


values = ["A", "B", "C"]
rotation = [1, 2, 0]
assert move_coordinates(values, rotation) == ["C", "A", "B"]
assert move_coordinates(move_coordinates(values, rotation), [2, 0, 1]) == values
```

### 11.2 Invariant subspaces

A subspace $W$ is invariant under $T$ if $T(W)\subseteq W$. This allows the restriction of $T$ to be studied as a transformation from $W$ to itself.

Every permutation preserves the constant vectors and the subspace of vectors whose coordinates sum to zero. Over the reals each vector decomposes uniquely into its mean component and a centred residual,

$$
x=\bar x\mathbf1+(x-\bar x\mathbf1).
$$

The intersection is zero because $nc=0$ for real $c$ implies $c=0$ when $n>0$. Over a field whose characteristic divides $n$, the constant vector of ones already has sum zero. The two invariant subspaces then intersect nontrivially. The usual division by $n$ in mean centring is undefined in that field.

### 11.3 Comparing algebraic structures

| Object | Operation | Closed collection | Invertible members |
|---|---|---|---|
| Endomorphisms of a set | Composition | All self-maps | Bijections |
| Square matrices over a field | Matrix multiplication | All square matrices of a fixed size | Full-rank matrices |
| Residues modulo $n>1$ | Multiplication | All residue classes | Classes coprime to $n$ |
| Polynomials over a field | Multiplication | All polynomials | Nonzero constants |

The distinction between closure and invertibility recurs throughout algebra. A set may be closed under composition or multiplication while only a subset forms a group under that operation.

## 12. Polynomial interpolation and linear operators

### 12.1 Evaluation as a linear map

Let $V$ be the polynomials of degree at most $d$ over a field $F$, including zero. Select $d+1$ distinct field elements $a_0,\ldots,a_d$. Evaluation gives a linear mapping

$$
E:V\to F^{d+1},\qquad
f\mapsto(f(a_0),\ldots,f(a_d)).
$$

Its kernel consists of polynomials with at least $d+1$ distinct roots. By the root bound the kernel is zero. Domain and codomain both have dimension $d+1$, so the map is surjective as well. Every vector of target values has a unique interpolating polynomial in $V$.

### 12.2 Lagrange basis

The polynomial taking value one at $a_i$ and zero at every other node is

$$
L_i(x)=\prod_{j\ne i}\frac{x-a_j}{a_i-a_j}.
$$

Distinct nodes guarantee that all denominators are nonzero. Evaluating the sum $f(x)=\sum_i y_iL_i(x)$ at any node recovers its assigned value. These polynomials are the inverse images under $E$ of the standard coordinate vectors.

The same argument works over the reals and finite fields. Numerical conditioning is relevant to floating-point evaluation. Over a finite field, the number of available distinct nodes is limited by the cardinality of the field.

### 12.3 A basis for functions on a finite set

Let $A$ have $n$ elements. For each $a\in A$, the indicator $e_a(x)=\mathbf1\{x=a\}$ defines a function into $F$. Every function on $A$ has the decomposition $f=\sum_{a\in A}f(a)e_a$. Evaluating at each point proves independence and uniqueness.

When $A=\mathbb F_q$, the indicators have polynomial representatives $1-(x-a)^{q-1}$. At $a$ the expression equals one. At each other point the power equals one, so the expression vanishes. This provides a constructive connection between interpolation, finite groups and vector spaces.

## 13. Connections and references

- [Discrete structures and computation](Discrete-Mathematics-and-Computation.md) applies these ideas to congruences, codes and automata.
- [Judson, Abstract Algebra: Theory and Applications](https://math.libretexts.org/Bookshelves/Abstract_and_Geometric_Algebra/Abstract_Algebra%3A_Theory_and_Applications_%28Judson%29) covers groups, rings, fields and extensions.
- [MIT 18.701, Algebra I](https://ocw.mit.edu/courses/18-701-algebra-i-fall-2010/) covers group actions and linear algebra.
