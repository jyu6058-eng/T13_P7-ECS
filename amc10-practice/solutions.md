# AMC 10 Technique Drills: Answers & Solutions

Problems are in [problems.md](problems.md). Every answer below was recomputed independently (brute force, exact arithmetic, coordinates, or numeric integration) by `build.py`.

## Answer key

| Category | Tier 1 | Tier 2 | Tier 3 |
|---|:---:|:---:|:---:|
| A1 Linear Equations & Word Problems | A1.1 **A** | A1.2 **E** | A1.3 **B** |
| A2 Quadratics & Polynomials | A2.1 **D** | A2.2 **E** | A2.3 **E** |
| A3 Functions | A3.1 **B** | A3.2 **A** | A3.3 **D** |
| A4 Sequences & Series | A4.1 **E** | A4.2 **C** | A4.3 **B** |
| A5 Exponents, Radicals & Logarithms | A5.1 **D** | A5.2 **A** | A5.3 **E** |
| A6 Inequalities & Optimization | A6.1 **A** | A6.2 **D** | A6.3 **B** |
| A7 Absolute Value & Floor | A7.1 **A** | A7.2 **E** | A7.3 **D** |
| N1 Divisors & Prime Factorization | N1.1 **D** | N1.2 **C** | N1.3 **C** |
| N2 GCD & LCM | N2.1 **A** | N2.2 **A** | N2.3 **E** |
| N3 Modular Arithmetic | N3.1 **E** | N3.2 **C** | N3.3 **E** |
| N4 Bases & Digits | N4.1 **D** | N4.2 **B** | N4.3 **A** |
| N5 Integer Equations | N5.1 **B** | N5.2 **A** | N5.3 **C** |
| C1 Permutations & Combinations | C1.1 **D** | C1.2 **B** | C1.3 **C** |
| C2 Complementary Counting & Inclusion–Exclusion | C2.1 **D** | C2.2 **B** | C2.3 **E** |
| C3 Stars & Bars | C3.1 **A** | C3.2 **E** | C3.3 **B** |
| C4 Casework | C4.1 **E** | C4.2 **A** | C4.3 **C** |
| C5 Recursion | C5.1 **B** | C5.2 **B** | C5.3 **E** |
| C6 Probability | C6.1 **B** | C6.2 **D** | C6.3 **D** |
| C7 Geometric Probability | C7.1 **E** | C7.2 **C** | C7.3 **C** |
| C8 Expected Value | C8.1 **C** | C8.2 **C** | C8.3 **E** |
| G1 Angle Chasing | G1.1 **A** | G1.2 **C** | G1.3 **D** |
| G2 Right Triangles | G2.1 **D** | G2.2 **C** | G2.3 **B** |
| G3 Similar Triangles & Area Ratios | G3.1 **A** | G3.2 **D** | G3.3 **E** |
| G4 Circles | G4.1 **A** | G4.2 **A** | G4.3 **C** |
| G5 Areas | G5.1 **C** | G5.2 **B** | G5.3 **D** |
| G6 Coordinate Geometry | G6.1 **E** | G6.2 **B** | G6.3 **B** |
| G7 3D Geometry | G7.1 **A** | G7.2 **C** | G7.3 **C** |
| S1 Mean, Median & Mode | S1.1 **D** | S1.2 **A** | S1.3 **C** |
| L1 Logic, Invariants & Games | L1.1 **B** | L1.2 **D** | L1.3 **E** |
| L2 Pigeonhole Principle | L2.1 **A** | L2.2 **B** | L2.3 **D** |

## Algebra

### A1 · Linear Equations & Word Problems

**A1.1** · Answer **(A)** $10$

The acid goes from $0.2\cdot 30 = 6$ liters to $6 + x$ liters, and the volume goes from $30$ to $30 + x$. Set $6 + x = 0.4(30 + x)$. Then $0.6x = 6$, so $x = 10$.

**A1.2** · Answer **(E)** $10$

Let $a, b, c$ be the fraction of the tank each pipe fills per hour. Then $a+b=\tfrac16$, $b+c=\tfrac1{10}$, and $a+c=\tfrac{2}{15}$. Adding all three gives $2(a+b+c) = \tfrac{5+3+4}{30} = \tfrac25$, so $a+b+c=\tfrac15$. Then $a = \tfrac15 - \tfrac1{10} = \tfrac1{10}$, and pipe A alone takes $10$ hours.

**A1.3** · Answer **(B)** $60$

Let $N$ be the number of visible steps, and say the escalator moves $k$ steps for each step Ann takes. Ann takes $30$ steps, so the escalator moves $30k$ steps during her trip and $N = 30 + 30k$. Ben takes $40$ steps in the time Ann takes $20$, so $N = 40 + 20k$. Subtracting gives $10k = 10$, so $k = 1$ and $N = 60$.

### A2 · Quadratics & Polynomials

**A2.1** · Answer **(D)** $43$

By Vieta's formulas, $r+s=7$ and $rs=3$. So $r^2+s^2=(r+s)^2-2rs=49-6=43$. You never need the roots themselves.

**A2.2** · Answer **(E)** $3x+2$

Since $x^2+x-2=(x-1)(x+2)$ has degree $2$, the remainder has the form $ax+b$, and $P(x) = (x-1)(x+2)Q(x) + ax + b$. Setting $x=1$ gives $a+b=5$. Setting $x=-2$ gives $-2a+b=-4$. Subtracting, $3a=9$, so $a=3$ and $b=2$. The remainder is $3x+2$. (Each wrong choice satisfies at most one of the two conditions.)

**A2.3** · Answer **(E)** $56$

Write the roots as $\tfrac{r}{q}, r, rq$. Their product is $r^3 = 64$, so $r = 4$. Their sum is $\tfrac4q + 4 + 4q = 14$, so $4q^2 - 10q + 4 = 0$ and $q = 2$ or $\tfrac12$. Either way the roots are $2, 4, 8$. The coefficient $b$ is the sum of the products of the roots two at a time: $2\cdot4 + 2\cdot8 + 4\cdot8 = 56$.

### A3 · Functions

**A3.1** · Answer **(B)** $-5$

$g(3)=8$, so $f(g(3))=f(8)=19$. Also $f(1)=5$, so $g(f(1))=g(5)=24$. The difference is $19-24=-5$.

**A3.2** · Answer **(A)** $-1$

Set $x=3$: $f(3) + 2f(-2) = 27$. Set $x=-2$, so that $1-x=3$: $f(-2) + 2f(3) = 12$. Doubling the second equation gives $4f(3) + 2f(-2) = 24$. Subtract the first equation to get $3f(3) = -3$, so $f(3) = -1$. Swapping $x$ with $1-x$ turns one equation into a system of two.

**A3.3** · Answer **(D)** $33$

Doubling $n$ appends a $0$ to its binary form, and $2n+1$ appends a $1$. So $f(n)$ counts the $1$s in the binary form of $n$, and we want numbers up to $100$ with exactly three $1$s. Below $64$ (six binary digits) there are $\binom63 = 20$. From $64$ to $100$ we need $64 + m$, where $m$ has two $1$s and $m \le 36$. Writing $m = 2^i + 2^j$ with $i < j$: every $i$ works for $j = 1, 2, 3, 4$ (that is $1+2+3+4 = 10$ values), and $i = 0, 1, 2$ work for $j = 5$ ($3$ more). The total is $20 + 13 = 33$.

### A4 · Sequences & Series

**A4.1** · Answer **(E)** $98$

Going from the $5$th term to the $12$th is $7$ steps and adds $58-23=35$, so the common difference is $5$. The $20$th term is $58 + 8\cdot5 = 98$.

**A4.2** · Answer **(C)** $\frac{25}{51}$

Each term splits as $\dfrac{1}{k(k+2)} = \dfrac12\left(\dfrac1k - \dfrac1{k+2}\right)$. Summing over $k = 1, 3, 5, \dots, 49$, everything cancels except $\dfrac12\left(1 - \dfrac1{51}\right) = \dfrac{25}{51}$.

**A4.3** · Answer **(B)** $6$

With first term $a$ and ratio $r$: $\dfrac{a}{1-r}=12$ and $\dfrac{a^2}{1-r^2}=48$. Factor the second as $\dfrac{a}{1-r}\cdot\dfrac{a}{1+r} = 48$, so $\dfrac{a}{1+r} = 4$. Now $a = 12(1-r) = 4(1+r)$ gives $r = \tfrac12$ and $a = 6$.

### A5 · Exponents, Radicals & Logarithms

**A5.1** · Answer **(D)** $100$

$4^{x+1} = 4\cdot 4^x = 4\cdot (2^x)^2 = 4\cdot 25 = 100$.

**A5.2** · Answer **(A)** $2\sqrt2$

Look for $(a+b\sqrt2)^2 = a^2 + 2b^2 + 2ab\sqrt2$ equal to $11 + 6\sqrt2$. The values $a = 3$, $b = 1$ work: $(3+\sqrt2)^2 = 11+6\sqrt2$. Likewise $(3-\sqrt2)^2 = 11 - 6\sqrt2$, and $3 - \sqrt2 > 0$. The difference is $(3+\sqrt2)-(3-\sqrt2) = 2\sqrt2$.

**A5.3** · Answer **(E)** $27$

Let $t = \log_a b$, so $\log_b a = \tfrac1t$ and $t + \tfrac1t = \tfrac{10}{3}$. Then $t = 3$ or $t = \tfrac13$. Since $t > 0$, $a$ and $b$ are on the same side of $1$, and $ab = 81 > 1$ means both exceed $1$. With $a > b > 1$ we get $\log_a b < 1$, so $t = \tfrac13$ and $b = a^{1/3}$. Then $ab = a^{4/3} = 81$, so $a = 81^{3/4} = 27$ (and $b = 3$).

### A6 · Inequalities & Optimization

**A6.1** · Answer **(A)** $7$

Complete the square in each variable: $(x-3)^2 + (y+2)^2 + 20 - 9 - 4 = (x-3)^2 + (y+2)^2 + 7$. The minimum is $7$, reached at $(3, -2)$.

**A6.2** · Answer **(D)** $24$

By AM–GM, $3x + 4y \ge 2\sqrt{3x\cdot 4y} = 2\sqrt{144} = 24$. Equality holds when $3x = 4y$, which together with $xy = 12$ gives $x = 4$ and $y = 3$.

**A6.3** · Answer **(B)** $2+\frac{2\sqrt3}{3}$

Fix $z$. Then $x + y = 6 - z$ and $x^2 + y^2 = 14 - z^2$. Real numbers $x$ and $y$ with a given sum and sum of squares exist exactly when $(x+y)^2 \le 2(x^2+y^2)$, which is the same as $(x-y)^2 \ge 0$. So we need $(6-z)^2 \le 2(14 - z^2)$, which simplifies to $3z^2 - 12z + 8 \le 0$. The larger root is $z = \dfrac{12 + \sqrt{48}}{6} = 2 + \dfrac{2\sqrt3}{3}$.

### A7 · Absolute Value & Floor

**A7.1** · Answer **(A)** $8$

The inequality means $-9 < 2x - 7 < 9$, so $-2 < 2x < 16$ and $-1 < x < 8$. The integers are $0, 1, \dots, 7$. There are $8$ of them.

**A7.2** · Answer **(E)** $36$

In the first quadrant the boundary is the segment $x + 2y = 6$ from $(6,0)$ to $(0,3)$. The region is symmetric across both axes, so it is a rhombus with vertices $(\pm6, 0)$ and $(0, \pm3)$. Its diagonals are $12$ and $6$, so its area is $\tfrac12\cdot12\cdot6 = 36$.

**A7.3** · Answer **(D)** $4$

Let $n = \lfloor x\rfloor$, an integer. Then $x^2 = 5n - 4 \ge 0$ forces $n \ge 1$, so $x > 0$ and $x = \sqrt{5n-4}$. The condition $n \le \sqrt{5n-4} < n+1$ becomes $n^2 \le 5n - 4$, which means $1 \le n \le 4$, and $5n - 4 < n^2 + 2n + 1$, which is always true. So $n = 1, 2, 3, 4$ give the four solutions $x = 1, \sqrt6, \sqrt{11}, 4$.

## Number Theory

### N1 · Divisors & Prime Factorization

**N1.1** · Answer **(D)** $24$

$360 = 2^3\cdot3^2\cdot5$. A divisor chooses an exponent of $2$ ($4$ ways), of $3$ ($3$ ways), and of $5$ ($2$ ways), for $4\cdot3\cdot2 = 24$ divisors.

**N1.2** · Answer **(C)** $13$

$12^k = 2^{2k}3^k$. By Legendre's formula, the exponent of $2$ in $30!$ is $15+7+3+1 = 26$, and the exponent of $3$ is $10+3+1 = 14$. We need $2k \le 26$ and $k \le 14$, so $k = 13$. The prime $2$ is the bottleneck here, not $3$.

**N1.3** · Answer **(C)** $15$

Pair each divisor $d$ with $n/d$. The product of all $\tau(n)$ divisors is $n^{\tau(n)/2}$. Only the primes $2$ and $3$ appear, so $n = 2^a3^b$ with $\tau = (a+1)(b+1)$. Matching exponents, $a\tau/2 = 30$ and $b\tau/2 = 15$, so $a = 2b$ and $b(2b+1)(b+1) = 30$. That gives $b = 2$ and $a = 4$, so $n = 144$ and $\tau(n) = 5\cdot 3 = 15$.

### N2 · GCD & LCM

**N2.1** · Answer **(A)** $61$

$n - 1$ must be a common multiple of $4$, $5$, and $6$, so it is a multiple of $\operatorname{lcm}(4,5,6) = 60$. The smallest $n > 1$ is $61$.

**N2.2** · Answer **(A)** $4$

Write $a = 12x$ and $b = 12y$ with $\gcd(x,y)=1$. Since $ab = \gcd(a,b)\cdot\operatorname{lcm}(a,b)$, we get $144xy = 12\cdot 360$, so $xy = 30 = 2\cdot3\cdot5$. Because $x$ and $y$ are coprime, each prime goes entirely to $x$ or entirely to $y$: $2^3 = 8$ ordered pairs, half of which have $x<y$. The answer is $4$: $(12,360)$, $(24,180)$, $(36,120)$, $(60,72)$.

**N2.3** · Answer **(E)** $13$

Let $d$ divide both numbers. Then $d$ divides their difference, $(n+1)^2+3 - (n^2+3) = 2n+1$. Since $4(n^2+3) = (2n+1)(2n-1) + 13$, $d$ also divides $13$. So $d \le 13$, and $n = 6$ gives $\gcd(39, 52) = 13$.

### N3 · Modular Arithmetic

**N3.1** · Answer **(E)** $9$

The units digits of powers of $7$ cycle through $7, 9, 3, 1$, with period $4$. Since $2026 \equiv 2 \pmod 4$, the units digit matches that of $7^2 = 49$, which is $9$.

**N3.2** · Answer **(C)** $53$

The numbers that are $2 \bmod 3$ and $3 \bmod 5$ are $8, 23, 38, 53, 68, \dots$ (start at $8$, step $15$). Check each one mod $7$: $8 \to 1$, $23 \to 2$, $38 \to 3$, $53 \to 4$. The answer is $53$, and every solution has the form $53 + 105k$.

**N3.3** · Answer **(E)** $579$

Only $n \bmod 7$ matters. Testing $n \equiv 0, 1, \dots, 6$ shows that $7$ divides $n^2+n+1$ exactly when $n \equiv 2$ or $n \equiv 4 \pmod 7$. Since $2026 = 7\cdot289 + 3$, the numbers $1$ through $2023$ contain $289$ of each residue, and $2024, 2025, 2026$ have residues $1, 2, 3$, which adds one more $n \equiv 2$. The total is $289 + 290 = 579$.

### N4 · Bases & Digits

**N4.1** · Answer **(D)** $3752_8$

Divide by $8$ repeatedly: $2026 = 8\cdot253 + 2$, $253 = 8\cdot31 + 5$, $31 = 8\cdot3 + 7$, and $3 = 8\cdot0+3$. Reading the remainders from last to first gives $3752_8$. Check: $3\cdot512 + 7\cdot64 + 5\cdot8 + 2 = 2026$.

**N4.2** · Answer **(B)** $8$

In base ten the equation says $3(5b+2) = b^2 + 7b + 6$, so $15b + 6 = b^2 + 7b + 6$ and $b^2 = 8b$. Thus $b = 8$, which is allowed because the digit $7$ needs $b \ge 8$. Check: $52_8 = 42$, and $42\cdot3 = 126 = 176_8$.

**N4.3** · Answer **(A)** $248$

The condition is $49a + 7b + c = 81c + 9b + a$, that is, $48a = 2b + 80c$, or $24a = b + 40c$. Every digit is at most $6$ (base $7$), and $a, c \ge 1$ because they are leading digits. Since $24a$ and $40c$ are multiples of $8$, so is $b$, which forces $b = 0$. Then $3a = 5c$, so $a = 5$ and $c = 3$, and $N = 5\cdot49 + 3 = 248$. Check: $248 = 3\cdot81 + 0\cdot9 + 5 = 305_9$.

### N5 · Integer Equations

**N5.1** · Answer **(B)** $6$

Reduce mod $3$: $5y \equiv 100$, that is, $2y \equiv 1$, so $y \equiv 2 \pmod 3$. Also $5y < 100$, so $y \le 19$. The values $y = 2, 5, 8, 11, 14, 17$ each give a positive integer $x$ (from $30$ down to $5$). That is $6$ pairs.

**N5.2** · Answer **(A)** $9$

Clearing denominators gives $6y + 6x = xy$, so $xy - 6x - 6y + 36 = 36$, that is, $(x-6)(y-6) = 36$. (This is Simon's Favorite Factoring Trick.) Both $x$ and $y$ exceed $6$, because $\tfrac1x < \tfrac16$. So $x - 6$ and $y - 6$ are positive, and $x - 6$ can be any of the $9$ positive divisors of $36$.

**N5.3** · Answer **(C)** $8$

Set $n^2 + 20n + 4 = m^2$ with $m \ge 0$. Completing the square, $(n+10)^2 - m^2 = 96$, so $(n+10-m)(n+10+m) = 96$. The two factors differ by $2m$, so they have the same parity, and since their product is even, both are even: $(2,48)$, $(4,24)$, $(6,16)$, $(8,12)$, or the negatives of these. Then $n + 10$ is half their sum, $\pm25, \pm14, \pm11, \pm10$, so $n = 15, 4, 1, 0, -35, -24, -21, -20$. That is $8$ integers.

## Counting & Probability

### C1 · Permutations & Combinations

**C1.1** · Answer **(D)** $336$

The offices are different, so order matters: $8 \cdot 7 \cdot 6 = 336$. Compare $\binom83 = 56$, which counts unlabeled three-person committees.

**C1.2** · Answer **(B)** $420$

There are $7$ letters, with A appearing $3$ times and N appearing twice. The count is $\dfrac{7!}{3!\,2!} = \dfrac{5040}{12} = 420$.

**C1.3** · Answer **(C)** $120$

A triangle inscribed in a circle is obtuse exactly when all three vertices lie inside some open semicircle, that is, within an arc of less than $180^\circ$. For the $12$-gon, that means the three vertices fit within $5$ consecutive steps of $30^\circ$. (Six steps would put two of them at opposite ends of a diameter, which makes a right angle.) For each obtuse triangle, take its vertex $P$ that comes first going counterclockwise along that short arc. The other two vertices are among the $5$ vertices that follow $P$. So the count is $12\cdot\binom52 = 120$. As a check, there are $60$ right triangles and $40$ acute ones, and $120 + 60 + 40 = 220$.

### C2 · Complementary Counting & Inclusion–Exclusion

**C2.1** · Answer **(D)** $67$

There are $50$ multiples of $2$ and $33$ multiples of $3$, but the $16$ multiples of $6$ are counted twice. The total is $50 + 33 - 16 = 67$.

**C2.2** · Answer **(B)** $3168$

Count the complement. A four-digit number with no $7$ has $8$ choices for its first digit (1–9 except 7) and $9$ choices for each other digit: $8\cdot 9^3 = 5832$. So the answer is $9000 - 5832 = 3168$.

**C2.3** · Answer **(E)** $13824$

Use inclusion–exclusion on the couples who do sit together. If $k$ particular couples each sit together, glue each into a block with $2$ internal orders: $2^k(8-k)!$ seatings. So the count is $\sum_{k=0}^{4} (-1)^k\binom4k 2^k (8-k)! = 40320 - 40320 + 17280 - 3840 + 384 = 13824$.

### C3 · Stars & Bars

**C3.1** · Answer **(A)** $36$

Line up the $10$ candies and choose $2$ of the $9$ gaps between them for dividers: $\binom92 = 36$.

**C3.2** · Answer **(E)** $165$

Write each variable as $2k+1$ with $k \ge 0$. Then $2(k_1+k_2+k_3+k_4) + 4 = 20$, so $k_1 + k_2 + k_3 + k_4 = 8$. By stars and bars there are $\binom{8+3}{3} = \binom{11}3 = 165$ solutions.

**C3.3** · Answer **(B)** $597$

Call the digits $d_1 \ge 1$ and $d_2, d_3, d_4 \ge 0$, each at most $9$. Substitute $e_1 = d_1 - 1$, so $0 \le e_1 \le 8$ and $e_1 + d_2 + d_3 + d_4 = 19$. Without the upper bounds there are $\binom{22}{3} = 1540$ solutions. Subtract those with $e_1 \ge 9$ ($\binom{13}{3} = 286$) and those with some $d_i \ge 10$ ($3\binom{12}{3} = 660$). Add back the overlaps: $e_1 \ge 9$ together with one $d_i \ge 10$ leaves a sum of $0$, which happens $3$ ways. (Two digits $\ge 10$ is impossible.) The total is $1540 - 286 - 660 + 3 = 597$.

### C4 · Casework

**C4.1** · Answer **(E)** $328$

Split on the units digit. If it is $0$, the hundreds digit has $9$ choices and the tens digit $8$: $72$. If it is $2$, $4$, $6$, or $8$, the hundreds digit has $8$ choices (not $0$, not the units digit) and the tens digit $8$: $4\cdot 8\cdot 8 = 256$. The total is $328$. The split is needed because the hundreds digit can never be $0$, so its number of choices depends on whether the units digit already used the $0$.

**C4.2** · Answer **(A)** $8$

Let the sides be $a \le b \le c$. The triangle inequality $a + b > c$ means $c < 10$, and $c \ge \tfrac{20}{3}$ means $c \ge 7$. If $c = 7$, then $a + b = 13$ with $b \le 7$: only $(6,7)$. If $c = 8$: $(4,8)$, $(5,7)$, $(6,6)$. If $c = 9$: $(2,9)$, $(3,8)$, $(4,7)$, $(5,6)$. The total is $1 + 3 + 4 = 8$.

**C4.3** · Answer **(C)** $105$

Split on chair $1$. If chair $1$ is chosen, chairs $2$ and $12$ are excluded, and we need $3$ non-adjacent chairs from the row of chairs $3$–$11$ ($9$ chairs). If chair $1$ is not chosen, we need $4$ non-adjacent chairs from the row $2$–$12$ ($11$ chairs). Choosing $k$ non-adjacent chairs from a row of $m$ can be done in $\binom{m-k+1}{k}$ ways: remove one chair from each of the $k-1$ required gaps, choose freely, then put them back. The total is $\binom73 + \binom84 = 35 + 70 = 105$.

### C5 · Recursion

**C5.1** · Answer **(B)** $89$

Let $w_n$ be the number of ways to climb $n$ steps. The last move is either a $1$-step or a $2$-step, so $w_n = w_{n-1} + w_{n-2}$, with $w_1 = 1$ and $w_2 = 2$. Continuing: $3, 5, 8, 13, 21, 34, 55, 89$. So $w_{10} = 89$.

**C5.2** · Answer **(B)** $3344$

Let $s_n$ count the good strings of length $n$. A good string either ends in B or C (any good string of length $n-1$, then $2$ choices), or ends in A, in which case the letter before that A is B or C ($2 s_{n-2}$ ways). So $s_n = 2s_{n-1} + 2s_{n-2}$, with $s_1 = 3$ and $s_2 = 8$. Then $s_3 = 22$, $s_4 = 60$, $s_5 = 164$, $s_6 = 448$, $s_7 = 1224$, and $s_8 = 3344$.

**C5.3** · Answer **(E)** $86$

Let $a_n$ be the number of $n$-move routes that end at $A$. A route ends at $A$ exactly when it was not at $A$ one move earlier, and from there exactly one move leads to $A$. So $a_n = 2^{n-1} - a_{n-1}$, with $a_0 = 1$. This gives $a_1, \dots, a_8 = 0, 2, 2, 6, 10, 22, 42, 86$.

### C6 · Probability

**C6.1** · Answer **(B)** $\frac{5}{36}$

The rolls $(2,6), (3,5), (4,4), (5,3), (6,2)$ are $5$ of the $36$ equally likely outcomes, so the probability is $\tfrac{5}{36}$.

**C6.2** · Answer **(D)** $\frac{15}{28}$

$\dfrac{\binom52\binom31}{\binom83} = \dfrac{10\cdot3}{56} = \dfrac{15}{28}$.

**C6.3** · Answer **(D)** $\frac56$

The prior probabilities are: two-headed $\tfrac14$, two-tailed $\tfrac14$, fair $\tfrac12$. The probability of two heads is $\tfrac14\cdot1 + \tfrac14\cdot0 + \tfrac12\cdot\tfrac14 = \tfrac38$. Given two heads, the coin is two-headed with probability $\tfrac{1/4}{3/8} = \tfrac23$ and fair with probability $\tfrac13$. So the third flip is heads with probability $\tfrac23\cdot1 + \tfrac13\cdot\tfrac12 = \tfrac56$.

### C7 · Geometric Probability

**C7.1** · Answer **(E)** $\frac{\pi}{4}$

The favorable points form a disk of radius $1$, which fits inside the square. The probability is $\dfrac{\pi\cdot1^2}{2^2} = \dfrac{\pi}{4}$.

**C7.2** · Answer **(C)** $\frac{7}{16}$

Measure the arrival times $x$ and $y$ in hours after 1:00, so $(x,y)$ is a uniform point in the unit square. They meet when $|x - y| \le \tfrac14$. The other points form two corner triangles with legs $\tfrac34$, of total area $\left(\tfrac34\right)^2 = \tfrac9{16}$. So the probability is $1 - \tfrac9{16} = \tfrac7{16}$.

**C7.3** · Answer **(C)** $\frac{\pi-2}{4}$

Since $x, y \le 1$, the side of length $1$ is the longest. The triangle exists when $x + y > 1$, and it is obtuse when the angle opposite the side of length $1$ is obtuse, which means $x^2 + y^2 < 1$. In the unit square, these points lie inside the quarter disk $x^2+y^2<1$ (area $\tfrac\pi4$) and above the line $x+y=1$. The triangle below that line (area $\tfrac12$) lies entirely inside the quarter disk, so the area is $\tfrac\pi4 - \tfrac12 = \tfrac{\pi-2}{4}$.

### C8 · Expected Value

**C8.1** · Answer **(C)** $\frac{91}{6}$

$\dfrac{1+4+9+16+25+36}{6} = \dfrac{91}{6}$. This is not $3.5^2 = \tfrac{49}{4}$: the expected value of a square is not the square of the expected value.

**C8.2** · Answer **(C)** $5$

There are $9$ pairs of neighbors. Each pair is mixed with probability $2\cdot\tfrac{5}{10}\cdot\tfrac59 = \tfrac59$. By linearity of expectation (no independence needed), the expected number of mixed pairs is $9\cdot\tfrac59 = 5$.

**C8.3** · Answer **(E)** $10$

Track how much of HTH you have built so far. Let $E_0$, $E_1$, $E_2$ be the expected number of remaining flips when you have nothing, when you have H, and when you have HT. Then $E_2 = 1 + \tfrac12\cdot0 + \tfrac12E_0$ (a T after HT leaves nothing useful), $E_1 = 1 + \tfrac12E_1 + \tfrac12E_2$ (an H keeps you at H), and $E_0 = 1 + \tfrac12E_1 + \tfrac12E_0$. These give $E_1 = 2 + E_2$ and $E_0 = 2 + E_1 = 5 + \tfrac12E_0$, so $E_0 = 10$. For comparison, HHT takes $8$ flips on average.

## Geometry

### G1 · Angle Chasing

**G1.1** · Answer **(A)** $15$

Each exterior angle is $180^\circ - 156^\circ = 24^\circ$. The exterior angles add up to $360^\circ$, so there are $360/24 = 15$ sides.

**G1.2** · Answer **(C)** $36$

Let $\angle BAC = x$. Since $AD = BD$, $\angle ABD = x$, and the exterior angle $\angle BDC = 2x$. Since $BD = BC$, $\angle BCD = \angle BDC = 2x$. Since $AB = AC$, $\angle ABC = \angle ACB = 2x$. The angles of triangle $ABC$ add to $x + 2x + 2x = 180^\circ$, so $x = 36^\circ$.

**G1.3** · Answer **(D)** $84$

Each angle of the pentagon is $108^\circ$, so $\angle FAE = 108^\circ - 60^\circ = 48^\circ$. Since $AF = AB = AE$, triangle $AFE$ is isosceles and $\angle AFE = \tfrac12(180^\circ - 48^\circ) = 66^\circ$. Likewise $\angle BFC = 66^\circ$. The angles around $F$ add to $360^\circ$, so $\angle EFC = 360^\circ - 60^\circ - 66^\circ - 66^\circ = 168^\circ$. The figure is symmetric about the perpendicular bisector of $\overline{AB}$, which passes through $F$ and $D$, so $\angle EFD = \tfrac12\cdot168^\circ = 84^\circ$.

### G2 · Right Triangles

**G2.1** · Answer **(D)** $8$

At first the top is $\sqrt{25^2 - 7^2} = 24$ feet up the wall. After sliding it is $20$ feet up, so the foot is $\sqrt{25^2 - 20^2} = 15$ feet from the wall. It moved $15 - 7 = 8$ feet.

**G2.2** · Answer **(C)** $6+6\sqrt3$

Drop the altitude from $A$ to the point $H$ on $\overline{BC}$. Triangle $ABH$ is a $45$-$45$-$90$ triangle, so $AH = BH = 6$. Triangle $AHC$ is a $30$-$60$-$90$ triangle whose short leg $AH = 6$ is opposite the $30^\circ$ angle, so $HC = 6\sqrt3$. Angles $B$ and $C$ are acute, so $H$ lies between them and $BC = 6 + 6\sqrt3$.

**G2.3** · Answer **(B)** $\frac{15}{2}$

The crease is the part of the perpendicular bisector of $\overline{AC}$ inside the rectangle. Put $A=(0,0)$ and $C = (8,6)$. The midpoint of $\overline{AC}$ is $M = (4,3)$. The crease meets $\overline{AB}$ at a point $P=(p,0)$ with $PA = PC$: $p^2 = (8-p)^2 + 36$, so $p = \tfrac{25}{4}$. Then $PM = \sqrt{(\tfrac{25}{4} - 4)^2 + 3^2} = \sqrt{\tfrac{81}{16} + 9} = \tfrac{15}{4}$. By symmetry about $M$, the crease has length $2\cdot\tfrac{15}{4} = \tfrac{15}{2}$.

### G3 · Similar Triangles & Area Ratios

**G3.1** · Answer **(A)** $45$

The sun's rays make similar right triangles, so height divided by shadow is the same for both: $\tfrac64 = \tfrac{h}{30}$, which gives $h = 45$.

**G3.2** · Answer **(D)** $42$

Since $\tfrac{AD}{AB} = \tfrac{AE}{AC} = \tfrac25$, triangle $ADE$ is similar to triangle $ABC$ with ratio $\tfrac25$. Its area is $\left(\tfrac25\right)^2\cdot 50 = 8$, so the quadrilateral has area $50 - 8 = 42$.

**G3.3** · Answer **(E)** $14$

First find $AF:FC$. Draw the line through $D$ parallel to $BF$, meeting $\overline{AC}$ at $G$. In triangle $ADG$, $E$ is the midpoint of $\overline{AD}$ and $EF \parallel DG$, so $AF = FG$. In triangle $CBF$, $DG \parallel BF$ and $CD:DB = 2:1$, so $CG:GF = 2:1$. Thus $AF : FG : GC = 1 : 1 : 2$, so $AF:FC = 1:3$. Now $[BFC] = \tfrac34\cdot24 = 18$ and $[BED] = \tfrac12[ABD] = \tfrac12\cdot\tfrac13\cdot24 = 4$. Triangle $BFC$ is made of triangle $BED$ and quadrilateral $EDCF$, so $[EDCF] = 18 - 4 = 14$.

### G4 · Circles

**G4.1** · Answer **(A)** $80$

Angles $\angle ABD$ and $\angle ACD$ are inscribed in the same arc $AD$, so $\angle ABD = 50^\circ$. In triangle $ABP$, $\angle BPC$ is the exterior angle at $P$, so $\angle BPC = \angle BAP + \angle ABP = 30^\circ + 50^\circ = 80^\circ$.

**G4.2** · Answer **(A)** $5$

Let the line meet the circle again at $B$. By power of a point, $PT^2 = PA\cdot PB$, so $144 = 8\cdot PB$ and $PB = 18$. Then $AB = 10$ is a diameter, and the radius is $5$.

**G4.3** · Answer **(C)** $\frac{\sqrt{65}}{2}$

Place $P$ at the origin with the chords along the axes, so their endpoints are $(-2,0)$, $(6,0)$ and $(0,-3)$, $(0,4)$. The center lies on the perpendicular bisector of each chord, so it is $\left(2, \tfrac12\right)$. The radius is the distance to $(6,0)$: $\sqrt{4^2 + \left(\tfrac12\right)^2} = \tfrac{\sqrt{65}}{2}$. (As a check, $2\cdot6 = 3\cdot4$, as intersecting chords require.)

### G5 · Areas

**G5.1** · Answer **(C)** $24\sqrt3$

The hexagon splits into $6$ equilateral triangles of side $4$, each with area $\tfrac{\sqrt3}{4}\cdot 16 = 4\sqrt3$. The total is $24\sqrt3$.

**G5.2** · Answer **(B)** $\frac{45}{2}$

Subtract the three corner right triangles from the rectangle: $[ABM] = \tfrac12\cdot10\cdot3 = 15$, $[MCN] = \tfrac12\cdot3\cdot5 = \tfrac{15}{2}$, and $[NDA] = \tfrac12\cdot5\cdot6 = 15$. So $[AMN] = 60 - \tfrac{75}{2} = \tfrac{45}{2}$.

**G5.3** · Answer **(D)** $\frac{100\pi}{3}-25\sqrt3$

Let the arcs cross at $X$. Then $AX = BX = AB = 10$, so triangle $ABX$ is equilateral, with area $25\sqrt3$. The region is the union of the $60^\circ$ sector centered at $A$ (bounded by $\overline{AB}$, $\overline{AX}$, and arc $BX$) and the $60^\circ$ sector centered at $B$, and these two sectors overlap in exactly triangle $ABX$. Each sector has area $\tfrac16\cdot100\pi = \tfrac{50\pi}{3}$, so the region has area $\tfrac{100\pi}{3} - 25\sqrt3$.

### G6 · Coordinate Geometry

**G6.1** · Answer **(E)** $9$

The slope is $\tfrac{-3 - 5}{6 - 2} = -2$. Moving $2$ units left from $(2,5)$ to $x = 0$ raises $y$ by $4$, so the $y$-intercept is $9$.

**G6.2** · Answer **(B)** $\frac{33}{2}$

By the shoelace formula, the area is $\tfrac12\left|1\cdot5 - 7\cdot2 + 7\cdot9 - 4\cdot5 + 4\cdot2 - 1\cdot9\right| = \tfrac12\left|-9 + 43 - 1\right| = \tfrac{33}{2}$. Or: the enclosing $6\times7$ box has area $42$; subtract three right triangles with areas $9$, $6$, and $\tfrac{21}{2}$.

**G6.3** · Answer **(B)** $\sqrt{61}$

Reflect the start across the $x$-axis to $P' = (3,-1)$, and reflect the end across the $y$-axis to $Q' = (-2, 5)$. The first leg is as long as the segment from $P'$ to the same point, and the last leg is as long as the segment from the same point to $Q'$. So the path is at least $P'Q' = \sqrt{5^2 + 6^2} = \sqrt{61}$. This is achieved, because segment $P'Q'$ crosses the $x$-axis at $\left(\tfrac{13}{6}, 0\right)$ before it crosses the $y$-axis at $\left(0, \tfrac{13}{5}\right)$, which is the required order.

### G7 · 3D Geometry

**G7.1** · Answer **(A)** $13$

$\sqrt{3^2 + 4^2 + 12^2} = \sqrt{169} = 13$.

**G7.2** · Answer **(C)** $6$

The water has volume $\pi\cdot 3^2\cdot 8 = 72\pi$. In the cup, water of depth $h$ forms a cone similar to the cup, with radius $h$ (the cup's radius equals its height). So $\tfrac13\pi h^2\cdot h = 72\pi$, $h^3 = 216$, and $h = 6$. (The cup holds $243\pi$, so nothing spills.)

**G7.3** · Answer **(C)** $3\sqrt3$

Place the cube at $[0,2]^3$ with the diagonal from $(0,0,0)$ to $(2,2,2)$. The plane is $x + y + z = 3$. It passes through the midpoints of the six edges that touch neither end of that diagonal: $(2,1,0)$, $(1,2,0)$, $(0,2,1)$, $(0,1,2)$, $(1,0,2)$, $(2,0,1)$. These form a regular hexagon with side $\sqrt{1^2+1^2} = \sqrt2$, so the area is $\tfrac{3\sqrt3}{2}\cdot(\sqrt2)^2 = 3\sqrt3$.

## Statistics & Logic

### S1 · Mean, Median & Mode

**S1.1** · Answer **(D)** $18$

Work with totals. The five numbers add to $5\cdot12 = 60$, and the six add to $6\cdot13 = 78$. The sixth number is $78 - 60 = 18$.

**S1.2** · Answer **(A)** $15$

The numbers add to $7\cdot 6 = 42$, and the middle (fourth) number is $5$. To make the largest number big, make the others small. The mode $8$ appears at least twice, and since $8 > 5$, those $8$s are above the median. If $8$ appears exactly twice, no other value may repeat, so the three numbers below the median are distinct; the smallest choice is $1, 2, 3$. (A second $5$ would tie the mode.) That gives $1, 2, 3, 5, 8, 8, x$ with $x = 42 - 27 = 15$. If $8$ appeared three times, the top three numbers would all be $8$. So the maximum is $15$.

**S1.3** · Answer **(C)** $10$

Say the list has $n$ numbers with mean $m$, so their sum is $nm$. Removing the largest number $L$: $nm - L = (n-1)(m-2)$, so $L = m + 2(n-1)$. Removing the smallest number $s$: $nm - s = (n-1)(m+3)$, so $s = m - 3(n-1)$. Then $L - s = 5(n-1) = 45$, so $n = 10$. One example is $3$, seven $31$s, $32$, and $48$, which has mean $30$.

### L1 · Logic, Invariants & Games

**L1.1** · Answer **(B)** $1$

C cannot be a knight, because a knight would never claim to be a knave. So C is a knave, and C's statement is false: not all three are knaves. A and B make contradictory claims, so at most one of them is a knight, and since not all are knaves, exactly one is. If A were the knight, there would be exactly one knave, which would make B a knight as well, a contradiction. So B is the only knight, and indeed exactly two people (A and C) are knaves.

**L1.2** · Answer **(D)** $7$

Replacing $a$ and $b$ with $|a-b|$ changes the sum by $a + b - |a-b| = 2\min(a,b)$, which is even. So the parity of the sum never changes. The starting sum is $55$, which is odd, so the final number is odd. Only $7$ is odd, and it can be reached: $9-6=3$, $8-7=1$, $5-4=1$, $3-2=1$; pair the four $1$s down to $0$; then $3-0 = 3$ and finally $10-3 = 7$.

**L1.3** · Answer **(E)** $36$

Work backward. Call a pile size losing if the player about to move loses with best play; $0$ is losing. A size is winning if some move reaches a losing size. Then $1$ is winning, $2$ is losing (its only move goes to $1$), $3$, $4$, $5$, $6$ are winning, $7$ is losing (its moves reach $6$, $4$, $3$), $8$ is winning, and $9$ is losing. From here the pattern repeats with period $7$: a size is losing exactly when $N \equiv 0$ or $2 \pmod 7$. Between $1$ and $50$ there are $7$ multiples of $7$ and $7$ numbers $\equiv 2 \pmod 7$ ($2, 9, \dots, 44$). That makes $14$ losing sizes and $50 - 14 = 36$ winning ones.

### L2 · Pigeonhole Principle

**L2.1** · Answer **(A)** $7$

The three colors are the boxes. With $6$ socks you could have exactly $2$ of each color, so $6$ is not enough. With $7$ socks, three colors holding at most $2$ each account for only $6$, so some color has at least $3$. The answer is $7$.

**L2.2** · Answer **(B)** $11$

Split $\lbrace 1, 2, \dots, 20\rbrace$ into the $10$ pairs $\lbrace 1,20\rbrace, \lbrace 2,19\rbrace, \dots, \lbrace 10,11\rbrace$, each with sum $21$. Any $11$ chosen numbers must include two from the same pair. Ten is not enough: $\lbrace 1, 2, \dots, 10\rbrace$ contains no two numbers with sum $21$. The answer is $11$.

**L2.3** · Answer **(D)** $16$

Write each number as $2^k\cdot m$ with $m$ odd. There are $15$ possible odd parts, $m = 1, 3, \dots, 29$, and the numbers with the same odd part form a chain such as $3, 6, 12, 24$, where each number divides the next. Among any $16$ numbers, two share an odd part, and the smaller one divides the larger. Fifteen is not enough: no number in $\lbrace 16, 17, \dots, 30\rbrace$ divides another, because the smallest multiple of any of them other than itself is at least $32$. The answer is $16$.
