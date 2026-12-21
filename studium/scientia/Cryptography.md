# Cryptography

Mathematical models of confidentiality, integrity, authentication, public verification and key management.

## Contents

1. [Classical terminology and mathematical models](#1-classical-terminology-and-mathematical-models)
2. [Symmetric encryption](#2-symmetric-encryption)
3. [Public-key cryptography](#3-public-key-cryptography)
4. [Hash functions and message authentication](#4-hash-functions-and-message-authentication)
5. [Authenticated encryption](#5-authenticated-encryption)
6. [Digital signatures](#6-digital-signatures)
7. [Randomness and key derivation](#7-randomness-and-key-derivation)
8. [Information-theoretic security](#8-information-theoretic-security)
9. [Computational security and proof structure](#9-computational-security-and-proof-structure)
10. [Worked problems](#10-worked-problems)
11. [Formal reasoning about guarantees](#11-formal-reasoning-about-guarantees)
12. [Trust, time and verification state](#12-trust-time-and-verification-state)
13. [References](#13-references)

## 1. Classical terminology and mathematical models

### 1.1 Substitution, transposition and state

A plaintext (明文) is an element of a message space $\mathcal M$. A ciphertext (密文) lies in a representation space $\mathcal C$. A key (密钥) selects an operation from a family indexed by $\mathcal K$.

Classical substitution systems replace symbols according to a mapping. Transposition systems rearrange symbol positions. The two operations act on different sets. For a fixed alphabet $A$ and length $n$, a symbol permutation belongs to the symmetric group of $A$, while a position permutation belongs to $S_n$.

A stateful system can be expressed by

$$
y_i=g(s_i,x_i),\qquad s_{i+1}=f(s_i,x_i).
$$

Consequently, the same input symbol may undergo different transformations at different positions. Mechanical rotor machines supplied a historical instance of evolving state. Enigma performed message transformations. The Turing–Welchman Bombe was a separate wartime analysis machine.

### 1.2 From transformations to guarantees

The mathematical description of a transformation establishes what it computes. A security definition additionally specifies the protected quantity, information visible to other parties, permissible interactions and the criterion for success.

| Property | Mathematical or operational question |
|---|---|
| Correctness 正确性 | Does legitimate recovery reproduce the message? |
| Confidentiality 机密性 | What information about the message is available to an observer? |
| Integrity 完整性 | Under what conditions can changed data be accepted? |
| Origin authentication 来源认证 | Which key holders could have produced an accepted record? |
| Freshness 新鲜性 | Is this record current for the receiving application? |

### 1.3 Message spaces and representations

A mathematical message can be a string, a tuple or an application object. Cryptographic interfaces usually consume octet sequences. Let $S$ denote serialization and $P$ parsing. On the supported object domain, the natural correctness requirement is $P(S(x))=x$.

A stronger requirement arises when independent implementations must agree on the bytes representing the same object. Let $x\sim y$ mean semantic equivalence. A canonical representation $S_c$ should satisfy

$$
S_c(x)=S_c(y)\iff x\sim y.
$$

The forward direction prevents distinct meanings from collapsing. The reverse direction prevents multiple encodings of one meaning. These requirements depend on the chosen notion of equality.

**Example — numerical values.** A decimal accounting system may distinguish a quoted amount of 1.00 from 1.0 because the recorded precision is meaningful. A purely numerical model may identify them. Choosing equality before defining the wire representation resolves which information a parser may discard.

### 1.4 Trust and observability

A security statement depends on the observation space. Represent a communicated record by $(A,C)$, where $A$ is publicly readable context and $C$ the encrypted representation. A file service may additionally expose an account identifier, time and byte count. The observable variable is then $O=(A,C,T,L)$.

For finite variables, the chain rule gives

$$
I(M;O)=I(M;A,T,L)+I(M;C\mid A,T,L).
$$

The first term concerns the observable context. The second concerns the additional information conveyed by the encrypted representation given the context. Stating what is public is necessary before interpreting a confidentiality definition.

## 2. Symmetric encryption

### 2.1 Scheme definition

A private-key encryption scheme consists of algorithms $(\operatorname{Gen},\operatorname{Enc},\operatorname{Dec})$. For a security parameter $\lambda$, key generation samples $K\gets\operatorname{Gen}(1^\lambda)$. For message $m$ and internal randomness $R$, write $C=\operatorname{Enc}_K(m;R)$.

Perfect correctness requires, for every supported message,

$$
\Pr_{K,R}[\operatorname{Dec}_K(\operatorname{Enc}_K(m;R))=m]=1.
$$

Some formal schemes allow a specified negligible correctness error. The definition concerns legitimate inputs. It does not specify the output associated with every other credential.

### 2.2 Inversion and randomization

A keyed permutation on a finite set has a unique inverse for a fixed key. Randomized encryption may associate several ciphertexts with one message.

For a fixed valid key $k$, let $S_m$ be the support of the ciphertext distribution for $m$. Deterministic recovery with perfect correctness implies $S_m\cap S_{m'}=\varnothing$ whenever $m\ne m'$. Otherwise a shared ciphertext would require two distinct outputs from the same function.

This is a correctness statement conditional on $k$. An observer without the key sees a distribution averaged over possible keys. The distinction becomes important in Section 8.

### 2.3 Primitive families

A block cipher specifies a keyed permutation of a fixed-width block. A stream cipher generates a keyed stream under a prescribed initialization procedure. A complete message-encryption scheme additionally defines framing, input limits, randomness or nonce requirements and integrity handling. These requirements belong to the selected standardized construction.

### 2.4 The distribution induced by encryption

For a discrete message space, write $q_k(c\mid m)$ for the conditional probability of observing $c$ given $m,k$, averaging over the encryption algorithm's randomness. Assume $M$ and $K$ are independent. The law of total probability gives

$$
P(C=c\mid M=m)=\sum_k P(K=k)q_k(c\mid m).
$$

Two kinds of averaging appear. The first concerns the fresh random choices of a single invocation. The second concerns uncertainty about the selected key. The resulting channel describes the distribution of one observation under the stated sampling model.

In particular, a distribution over a sequence of observations depends on which random quantities are shared across observations. The single-observation marginal does not determine the joint law.

### 2.5 Repeated measurements and correctness

For a supported message $m$, suppose the probability of a legitimate recovery error is bounded by $\delta$. For $n$ legitimate operations satisfying this same bound, let $E_i$ denote failure at operation $i$. Then

$$
P\left(\bigcup_{i=1}^n E_i\right)\le\sum_{i=1}^nP(E_i)\le n\delta.
$$

No independence assumption is needed for this union bound. Under independent failures with common probability $\delta$, the exact probability becomes $1-(1-\delta)^n$. These formulas describe the event defined at the outset. They do not convert a measured storage failure rate into a theorem about cryptographic correctness.

### 2.6 Three meanings of reversibility

| Mapping | Condition | Consequence |
|---|---|---|
| Fixed-key permutation | Bijection on a finite domain | Every output has a unique inverse |
| Randomized encryption | Correctness on honestly generated representations | Several representations may recover the same message |
| Authenticated opening | Partial recovery defined through an acceptance predicate | Inputs outside the accepted domain yield rejection |

Even when the top-level API always returns a value, representing rejection explicitly extends its codomain. A decoder returning an empty string on failure identifies a legitimate empty message with an error. A tagged result type preserves the distinction.

## 3. Public-key cryptography

### 3.1 Public and private roles

An asymmetric scheme samples a paired public key and private key,

$$
(pk,sk)\gets\operatorname{Gen}(1^\lambda).
$$

For public-key encryption, anyone with the authenticated public key can encrypt to the recipient. The matching private key enables decryption. A digital signature scheme reverses the distribution of authority over its two operations. The private key authorizes signing, and the public key allows verification. Signing and encryption have distinct definitions.

### 3.2 Key establishment and hybrid encryption

A key encapsulation mechanism (KEM) provides algorithms for key generation, encapsulation and decapsulation. Abstractly,

$$
(c_K,K)\gets\operatorname{Encaps}(pk),\qquad
K'\gets\operatorname{Decaps}(sk,c_K).
$$

Correctness relates $K'$ to $K$ for a legitimately generated encapsulation. A hybrid protocol combines key establishment with symmetric protection of application data. The protocol specifies which identities and contextual fields are bound to the session.

A public key's availability and its association with a named party are separate facts. Certificates, trusted directories or independently verified fingerprints can establish the association under their respective trust models.

### 3.3 Separating authority from possession

Consider the distribution of a signed research release. A maintainer holds a signing key, a hosting service distributes files and a reader holds a trusted verification key. Verification can take place without granting the reader signing authority. The hosting service can transfer the same document to many readers without receiving the maintainer's private key.

The reader must still associate the verification key with the intended maintainer. A certificate expresses a statement under an issuer's signature. Acceptance depends on a trust anchor, identity matching, the certificate's validity interval and the applicable usage policy. The mathematical verification result supplies one condition of this broader decision.

### 3.4 Key establishment and identities

In a two-party exchange, three statements are logically distinct.

1. The parties obtained equal shared values.
2. Each party associated the exchange with the intended peer.
3. Each party received evidence that the other holds the agreed value.

The first is an agreement property, the second an authentication property and the third a key-confirmation property. Protocol specifications must identify which participants receive which guarantees. A theorem covering one of them cannot establish the other two without further assumptions.

### 3.5 Envelope encryption as a dependency graph

A file management system can separate the key used for content from the means of authorizing access to that key. Let $K_D$ be a data key, $C$ a protected document and $W_i$ a protected representation of $K_D$ for recipient $i$. The logical record is $(C,W_1,\ldots,W_r)$.

For content size $n$ and recipient records of sizes $s_i$, the storage cost is $|C|+\sum_i s_i$, excluding any shared header. Storing an entire encrypted copy per recipient would require a sum of $r$ content sizes. The logical distinction explains how access metadata can scale differently from content storage. It does not grant retroactive control over copies or keys already obtained by recipients.

## 4. Hash functions and message authentication

### 4.1 Cryptographic hashes

A fixed-output hash maps arbitrary supported byte strings to $n$-bit digests,

$$
H:\mathcal M\to\{0,1\}^n.
$$

Whenever the domain contains more than $2^n$ messages, the pigeonhole principle guarantees that some inputs share a digest. A digest consequently cannot serve as a reversible serialization.

A file digest provides an integrity comparison relative to a trusted reference value. A hash alone contains no assertion about the identity of its producer.

### 4.2 Message authentication codes

A message authentication code (消息认证码, MAC) uses a shared secret. For tag $t\gets\operatorname{Tag}_K(m)$, correctness requires $\operatorname{Verify}_K(m,t)=1$.

A verifier holding the same MAC key can generate tags. Consequently, a valid shared-key tag does not distinguish which member of the key-sharing group produced it.

| Mechanism | Secret needed to produce | Secret needed to verify | Confidentiality by itself |
|---|---|---|---|
| Public digest | No | No | No |
| MAC | Shared key | Shared key | No |
| Signature | Signing key | No | No |
| Symmetric AEAD | Shared key | Shared key | Yes, for plaintext |

### 4.3 Digest equality and document identity

Let $\mathcal M$ be a finite input set containing $N$ objects and let $H$ take at most $D$ values. The nonempty fibres of $H$ partition $\mathcal M$. At least one fibre therefore contains at least $\lceil N/D\rceil$ objects.

This counting result concerns existence. It gives no procedure for obtaining particular inputs and no estimate of computational effort. In document management, a trusted digest comparison is a check on a byte representation. The surrounding record identifies the intended version, owner and release policy.

### 4.4 Authentication scope

Suppose a report consists of a numerical table $X$, a unit label $U$ and a reporting date $T$. If the signed record contains only $X$, the verification statement is unchanged when the display layer selects another date or unit. The application must decide which fields carry meaning before selecting the signed representation.

For example, 120 expressed in dollars and 120 expressed in thousands of dollars have identical numerical entries and different interpretations. The unit belongs to the semantic data model. A protected report should bind the relevant units, dates and identifiers under a documented schema.

### 4.5 Provenance and reproducibility

A digest can identify an input file within a reproducibility record. A signed record can associate the declared inputs, software release and outputs with a verification key. Numerical reproduction requires further information such as environment versions, random seeds and tolerance policies. Signature verification by itself cannot establish that a computation was performed correctly.

This distinguishes two common uses of equality. Artifact integrity concerns exact bytes. Numerical validation may compare values within specified absolute and relative tolerances. The comparison rule belongs in the verification methodology.

## 5. Authenticated encryption

Authenticated encryption with associated data (AEAD, 带关联数据的认证加密) defines operations on a key $K$, nonce $N$, message $M$ and associated data $A$,

$$
C=\operatorname{Seal}_K(N,M,A),\qquad
\operatorname{Open}_K(N,C,A)\in\mathcal M\cup\{\bot\}.
$$

The symbol $\bot$ denotes rejection. Associated data is authenticated and may remain visible. A protocol might place a record type in the associated data and the record contents in the plaintext.

### 5.1 Correctness, rejection and key identity

For legitimate inputs, opening a sealed record with the same inputs returns $M$. A failed authentication check yields rejection. An empty message is a successful recovery value distinct from rejection.

Three questions arise when a human supplies a passphrase.

1. How is the passphrase represented and converted into key material?
2. Does the derived key permit authenticated recovery of this record?
3. Does the protocol require the record to be uniquely bound to a single key?

The third question concerns **key commitment**. Ordinary correctness states what happens with the intended key. It does not establish a universal uniqueness theorem over all other keys. Applications requiring key commitment need an explicit guarantee in their selected protocol.

### 5.2 Record and sequence semantics

Validating a record authenticates its protected inputs. Ordering, completeness and freshness require corresponding protocol semantics. In particular, a valid historical record may remain valid after a newer record exists. An application that requires the latest revision needs independent revision state.

Nonce requirements are construction-specific. A nonce is usually public. A salt belongs to a derivation operation. Their roles differ even when both are represented by byte strings.

### 5.3 Authentication as a partial function

For fixed key and public context, define the accepted domain

$$
\mathcal V_{K,N,A}=\{c:\operatorname{Open}_K(N,c,A)\ne\bot\}.
$$

Restriction to this domain produces an ordinary function into the message space. Correctness puts legitimately sealed values in the accepted domain. It says nothing about how the application should interpret a message after recovery.

A document can pass cryptographic verification and still refer to a retired schema version. Conversely, an incomplete stream can expose a syntactically valid prefix before the complete record has been verified. The parser's success criterion and the authenticated reader's success criterion must remain separate.

### 5.4 A model of acceptance across layers

Write $V$ for successful cryptographic verification, $S$ for schema acceptance and $U$ for satisfaction of application policy. If all three are required, the event of application acceptance is $A=V\cap S\cap U$. Provided the conditioning events have positive probability,

$$
P(A)=P(V)P(S\mid V)P(U\mid V,S).
$$

This factorization follows from conditional probability. Multiplying independently measured marginal success rates generally gives a different quantity. In operational telemetry, schema acceptance should be calculated over records that reached that stage.

**Example.** Of 1,000 records, 990 pass verification, 980 also satisfy the schema and 970 meet policy. The stage rates are $990/1000$, $980/990$ and $970/980$. Their product is exactly 0.97. These are operational counts, with no interpretation as cryptographic security parameters.

## 6. Digital signatures

A signature scheme consists of key generation, signing and verification algorithms. For a valid key pair, message $m$ and signing randomness $R$ where applicable,

$$
\Pr[\operatorname{Verify}_{pk}(m,\operatorname{Sign}_{sk}(m;R))=1]=1
$$

for perfectly correct schemes. Verification binds the signature to the byte representation under the verification key. The surrounding system establishes what the verified bytes mean.

**Example — structured documents.** Two JSON objects may encode identical key–value associations in different orders. Their serialized bytes can differ. A protocol must specify whether it signs the original bytes or a defined canonical representation. Canonicalization has to be shared by the producer and verifier.

A signature on a document does not hide the document, prove when it was signed or establish that a named person personally initiated the operation.

### 6.1 A correctness diagram for independent implementations

Let $S_A$ and $S_B$ denote serialization by two implementations. A signature generated by A is verified by B against bytes. If the application reconstructs the signed bytes from a structured record, compatibility requires

$$
S_A(x)=S_B(P_B(S_A(x)))
$$

for every admissible signed representation. Parser $P_B$ must preserve all distinctions needed to reproduce the original bytes. A protocol that verifies the transmitted bytes directly has a different interoperability contract.

**Example — a reproducible fixture.** The following example compares two serializations of a fixed dictionary. It illustrates a local representation choice. A cross-language canonicalization standard would additionally define the permitted numbers, Unicode treatment and ordering rules.

```python
import json

first = {"unit": "CAD", "amount": 120}
second = {"amount": 120, "unit": "CAD"}

assert first == second
assert json.dumps(first) != json.dumps(second)


def serialize_fixture(record):
    return json.dumps(
        record,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")


assert serialize_fixture(first) == serialize_fixture(second)
```

### 6.2 Time and historical validation

A signed record may contain a date. Verification establishes that the date was included in the signed representation. Determining when a signature actually existed can require independent time evidence. Long-term validation also depends on historical trust information and the policy applied at the relevant time.

For archival work, record the distinction between the date represented in the data, the time of signing and the time of verification. They may differ substantially.

## 7. Randomness and key derivation

### 7.1 Probability distributions

For a random variable $K$ with finite support, the largest mass determines its min-entropy,

$$
H_\infty(K)=-\log_2\max_k\Pr(K=k).
$$

A uniform $n$-bit key has $H_\infty=n$. A human-selected string represented by $n$ bits need not follow this distribution. An encoding length alone does not determine uncertainty.

Random variables are independent when their joint distribution factors. Uncorrelated samples need not be independent. For cryptographic operations, randomness comes from the platform or a maintained cryptographic library. A reproducibly seeded simulation generator serves a different statistical purpose.

### 7.2 Derivation interfaces

| Input or parameter | Role |
|---|---|
| Passphrase 口令 | Human-supplied secret under a defined text-encoding policy |
| Salt 盐值 | Public diversification input for derivation |
| Cost parameters | Time, memory or parallelism settings required for reproducibility |
| Context label | Identifies the purpose of a derived key |
| Derived key | Key material in the form required by the consuming algorithm |

Password-based derivation and derivation from existing key material have different assumptions. Argon2id is specified for password-based applications. HKDF defines extraction and expansion of existing key material. Deterministic derivation cannot create independent source entropy absent from its inputs.

### 7.3 Entropy under deterministic transformations

For a discrete source $X$ and $Y=f(X)$, the conditional entropy $H(Y\mid X)$ vanishes. Expanding the joint entropy in both orders gives

$$
H(X)=H(Y)+H(X\mid Y).
$$

Therefore $H(Y)\le H(X)$, with equality when $X$ can be reconstructed from $Y$ on the support of the distribution. A longer representation of the same variable need not carry more information.

For independent public context $S$, applying this argument conditionally yields $H(f(X,S)\mid S)\le H(X\mid S)=H(X)$. This clarifies the difference between introducing a public diversification parameter and supplying additional private randomness.

### 7.4 A distribution with unequal masses

Consider a categorical variable taking four labels with probabilities $1/2,1/4,1/8,1/8$. Its support can be described with two bits, its Shannon entropy is 1.75 bits and its min-entropy is one bit. Each measure answers a distinct question. A count of allowed labels alone determines only the maximum entropy attainable under the support constraint.

```python
from math import log2

masses = (0.5, 0.25, 0.125, 0.125)
support_entropy = log2(len(masses))
shannon_entropy = -sum(p * log2(p) for p in masses)
min_entropy = -log2(max(masses))

assert (support_entropy, shannon_entropy, min_entropy) == (2, 1.75, 1)
```

### 7.5 Reproducibility across time

A derivation specification includes the algorithm identifier, parameter values, salt and credential representation. Parameters associated with an old record may differ from current defaults. Reproduction therefore depends on the original specification remaining available. A compatibility test should include records created under prior supported versions.

Changes in text normalization can alter the byte representation of an otherwise identical-looking credential. An established format's encoding rules determine the intended behaviour. A user interface should avoid undocumented normalization.

## 8. Information-theoretic security

### 8.1 Perfect secrecy

For discrete variables with finite entropies, a perfect secrecy condition is

$$
\Pr(M=m\mid C=c)=\Pr(M=m)
$$

for every $c$ of positive probability and every $m$. Equivalently, $I(M;C)=0$. A scheme-level requirement specifies which message distributions and public observables are covered.

### 8.2 Key entropy and correctness

Suppose $H(M\mid K,C)=0$ and $I(M;C)=0$. Then

$$
\begin{aligned}
H(M)&=H(M\mid C)\\
&=H(M\mid C)-H(M\mid K,C)\\
&=I(M;K\mid C)\\
&\le H(K\mid C)\le H(K).
\end{aligned}
$$

Therefore $H(K)\ge H(M)$ under these assumptions. For a uniform message on $2^n$ possible values, perfect secrecy with exact recovery requires at least $n$ bits of key entropy. This bound belongs to the perfect-secrecy model. It is not a sizing rule for computational encryption.

### 8.3 Posterior invariance as independence

Bayes' rule for an outcome $m$ of positive prior mass gives

$$
\frac{P(M=m\mid C=c)}{P(M=m)}
=\frac{P(C=c\mid M=m)}{P(C=c)}.
$$

The left side equals one throughout the support if and only if the conditional observation law is the same for every supported message. This relates the posterior definition to the forward distribution in Section 2.4.

If the observation includes public context $A$, the appropriate conditional independence statement may instead be $I(M;C\mid A)=0$. Even then $I(M;A,C)=I(M;A)$ need not vanish. The choice of conditioning variables is part of the definition.

### 8.4 A finite probability example

Let $U,V$ be independent fair bits and define $W=U\oplus V$. The four possible pairs occur with equal probability.

| $U$ | $V$ | $W$ |
|---:|---:|---:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

Given either value of $W$, $U$ remains uniform. Thus $I(U;W)=0$. Given both $V$ and $W$, the value of $U$ is determined. Consequently $H(U\mid V,W)=0$. Perfect marginal independence and exact conditional reconstruction can coexist. The statement depends on the specified joint distribution.

### 8.5 Approximate recovery

Suppose $M$ takes $m\ge2$ values and a decoder using $K,C$ makes an error with probability $p_e$. The conditional entropy bound from Fano's inequality yields

$$
H(M\mid K,C)\le h_2(p_e)+p_e\log_2(m-1).
$$

The chain rule implies $H(M\mid C)\le H(K)+H(M\mid K,C)$. Under perfect secrecy, combining these facts gives

$$
H(M)\le H(K)+h_2(p_e)+p_e\log_2(m-1).
$$

At zero error this reduces to the earlier inequality. The derivation isolates exactly where the perfect-correctness assumption entered the original proof.

## 9. Computational security and proof structure

### 9.1 Computational indistinguishability

Two distribution families $(X_\lambda)$ and $(Y_\lambda)$ are computationally indistinguishable when every probabilistic polynomial-time test $D$ has negligible difference

$$
\left|\Pr[D(X_\lambda)=1]-\Pr[D(Y_\lambda)=1]\right|.
$$

A nonnegative function $\mu$ is negligible if for every positive integer $c$ there exists $N_c$ such that $\mu(\lambda)<\lambda^{-c}$ whenever $\lambda>N_c$. These quantifiers concern families of experiments indexed by $\lambda$.

### 9.2 Composition of guarantees

Suppose intermediate distributions $X,Y,Z$ satisfy bounds $\epsilon_1$ and $\epsilon_2$ for the same test. Write $p_U=\Pr[D(U)=1]$. The triangle inequality yields

$$
|p_X-p_Z|\le |p_X-p_Y|+|p_Y-p_Z|
\le\epsilon_1+\epsilon_2.
$$

A fixed finite sum of negligible functions is negligible. This elementary argument illustrates how a proof can combine intermediate guarantees. Each bound still requires its own justification under the same model.

### 9.3 Scope of formal results

A security theorem specifies a model, assumptions, permitted observations and a conclusion. Functional tests establish behaviour on selected inputs. Interoperability tests establish agreement across implementations. Neither test establishes a universal security theorem. A theorem about an algorithm also leaves implementation-specific issues such as credential handling and memory exposure to separate review.

### 9.4 Statistical distance and event probabilities

For distributions $P,Q$ on a common finite alphabet, total variation distance is

$$
d_{TV}(P,Q)=\tfrac12\sum_x|p(x)-q(x)|.
$$

The signed differences sum to zero, so their positive and negative parts have equal magnitude. The set $A=\{x:p(x)>q(x)\}$ collects the entire positive part. Hence $d_{TV}(P,Q)=\max_B|P(B)-Q(B)|$.

A deterministic mapping partitions the source alphabet into fibres. Summing signed differences within each fibre before taking absolute values can only decrease the total by the triangle inequality. Thus statistical distance cannot increase under common deterministic post-processing.

### 9.5 Reading a formal statement

A proof should identify the random variables, order of sampling, inputs available to each participant, quantifiers and event being bounded. In particular, averaging over randomly selected inputs differs from establishing a property for every supported input. Correctness for one software version also needs a compatibility argument before it can be extended to records created by another version.

## 10. Worked problems

**Conditional correctness.** Suppose an encoder preserves all valid strings, including the empty string, but reports failure by returning an empty string. Can a caller implement the exact acceptance predicate from the return value? No. A successful empty output and rejection have identical observations. A separate status component or exception restores the distinction.

**Public information.** Let $M$ be uniform on four document categories and let $A$ be a public label distinguishing the first pair from the second pair. Then $H(M)=2$ and $H(M\mid A)=1$. If $I(M;C\mid A)=0$, the combined observation still conveys one bit. The label fully accounts for this information.

**A composition proof.** Three successive distribution comparisons provide valid bounds $\epsilon$, $2\epsilon$ and $\delta$ under the same assumptions. Repeated triangle inequalities give $3\epsilon+\delta$, capped at one for probability differences. Combining unrelated models would require first establishing a common experiment.

## 11. Formal reasoning about guarantees

### 11.1 Correctness under composition

Suppose a record passes through a serializer, an authenticated storage interface and a parser. Let $S$ serialize an object $x$, let $P$ parse a valid byte sequence and let $E,D$ denote a matched pair of protected storage and recovery operations with credentials implicit. Assume the following contracts hold over the specified domains,

$$
P(S(x))=x,\qquad D(E(b))=b.
$$

Then for supported objects and legitimate successful operations,

$$
P(D(E(S(x))))=P(S(x))=x.
$$

The first equality requires the serializer's output to be inside the storage interface's accepted input domain. The second requires the recovered bytes to belong to the parser's domain. A size limit, a character conversion or a change in the interpretation of a field can invalidate the end-to-end statement while each component satisfies a narrower local contract.

**Example.** An integer identifier containing leading zeros is carried as the string `0017`. A parser converting the field to an integer and then rendering it as text returns `17`. The byte-level archival identity may hold perfectly although the application round trip fails. The object model and parsing specification determine whether this change is permissible.

### 11.2 Independent randomness and reproducible checks

Let $X$ be an object and $C_1,C_2$ be two independently generated protected representations conditional on the same message and credential. An application may require both recoveries to reproduce $X$. It generally has no requirement that the stored representations coincide.

A deterministic reference test can instead compare parsed outputs, include a known valid fixture supplied by the format maintainer, and verify the documented behaviour for invalid inputs. A round-trip check using only one implementation can miss a shared interpretation error. A second implementation or published interoperability fixture provides an external reference.

### 11.3 Fixed and random quantities

A statement of the form

$$
\forall m\in\mathcal M,\qquad \Pr_R[F(m,R)=1]\ge 1-\delta
$$

holds separately for every supported input with randomness drawn according to the specified law. It implies the corresponding average guarantee for an independently sampled message. A guarantee averaged over a particular message distribution does not in general imply the original uniform bound.

For a small illustration, consider an application parser accepting all documents except one rare schema. The observed success rate can exceed 99.99% even though every document of that schema fails. Reporting both overall and class-conditional results exposes this distinction. This example concerns functional validation and carries no inference about the strength of encryption.

### 11.4 Three distinct forms of evidence

| Evidence | What it establishes | Remaining assumptions |
|---|---|---|
| Mathematical proof | An implication within a defined model | Definitions and hypotheses apply |
| Conformance test | Agreement on the tested inputs | Fixtures represent the intended semantics |
| Operational observation | Behaviour in a deployed environment | Observation process and sampling are appropriate |

A proof can apply to all inputs in a formal domain without covering every implementation. A test can reveal that software deviates from the model without refuting the theorem. An operational measure can depend on conditions absent from both. Keeping the evidence types separate improves the interpretation of technical claims.

## 12. Trust, time and verification state

### 12.1 Historical records and ordering

Let $r_i$ denote a valid record representing revision $i$. The predicate $V(r_i)$ establishes that the record satisfies its verification procedure. The application may additionally require a predicate $F(r_i,s)$ expressing consistency with previously retained state $s$.

For a strictly increasing revision model, acceptance might require $i>s$. This condition permits gaps. A contiguous event log instead requires $i=s+1$. The stricter rule detects a missing intermediate event but also requires a policy for out-of-order delivery. A historical reader may intentionally retrieve any past revision. These are different application semantics applied to the same record-verification result.

If revisions can branch, one integer is insufficient to represent the full partial order. Two revisions can have a common predecessor without either being an ancestor of the other. A history model must specify whether the operation requires a particular revision, a descendant of an accepted revision or the current head under an external authority.

### 12.2 Identity over a credential lifecycle

A stable application identity can be associated with several verification keys across time. The interval during which a key is authorized and the interval during which a historical record remains meaningful need not coincide.

Consider a release published during the authorized lifetime of a signing key. A later verification can require distinct evidence for the following propositions.

- The signature verifies against the archived public key.
- The public key was associated with the publisher under the applicable policy.
- The release existed at the claimed time.
- The relevant trust policy permits historical acceptance.

The first proposition is a cryptographic calculation. The others depend on provenance, time evidence and policy. A single Boolean status that merges all four can obscure why a historical record was rejected.

### 12.3 Failure semantics

An interface may distinguish malformed input, unsupported format, denied operation, verification failure and unavailable storage. A caller deciding whether a document is available must account for all of these states.

| Outcome | Meaning for a reader |
|---|---|
| Verified nonempty result | Candidate content is available for application validation |
| Verified empty result | A valid document of length zero was recovered |
| Rejection | No verified result is available |
| Unsupported version | Compatibility is unresolved |
| Interrupted operation | Completion has not been established |

Diagnostic detail supplied to a trusted operator and information returned to an external caller may have different requirements. The external result should comply with the protocol's specified error behaviour.

### 12.4 Worked example of a verification invariant

Suppose a processing system may move a record through states received, verified, parsed and published. A failed operation transitions to a terminal rejected state. Define $I$ as the implication that every published record has previously passed verification and parsing.

An induction over state transitions proves $I$ if the initial state contains no published record, the only transition into publication comes from a successfully parsed state, and every transition into parsing requires successful verification of the same immutable record. The identity condition is essential. A proof tracking only the existence of a prior verification event omits which record was verified.

This is a state-machine invariant, independent of the particular verification algorithm. It connects application correctness with the transition systems developed in [Discrete mathematics and computation](Discrete-Mathematics-and-Computation.md).

## 13. References

- [Boneh and Shoup, A Graduate Course in Applied Cryptography](https://crypto.stanford.edu/`dabo/cryptobook/) — formal definitions and proofs.
- [The National Museum of Computing, Turing–Welchman Bombe](https://www.tnmoc.org/bombe) — historical context.
- [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116) — authenticated encryption interface.
- [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869) and [RFC 9106](https://www.rfc-editor.org/rfc/rfc9106) — HKDF and Argon2.
- [RFC 8032](https://www.rfc-editor.org/rfc/rfc8032) — EdDSA signature specification.
- [Information theory](Information-Theory.md) — entropy and conditional mutual information.
- [Abstract algebra](Abstract-Algebra.md) — permutations and invertible mappings.
- [RFC 9771, Section 4.3.3](https://www.rfc-editor.org/rfc/rfc9771#section-4.3.3) — key commitment.
