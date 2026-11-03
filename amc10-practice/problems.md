# AMC 10 Technique Drills: Problems

90 problems in 30 technique categories, three per category: Tier 1 ≈ AMC 10 problems 1–10, Tier 2 ≈ 11–18, Tier 3 ≈ 19–25 (estimates). Answers and worked solutions are in [solutions.md](solutions.md). Every answer is checked by computer in `build.py`.

## Algebra

### A1 · Linear Equations & Word Problems

*Key idea:* Name the unknowns, turn each sentence into an equation, and solve the system. Rates add; amount = rate × time.

**A1.1** · Tier 1 (Warm-up, ≈ #1–10)

A chemist has $30$ liters of a solution that is $20\%$ acid. How many liters of pure acid must be added to make a solution that is $40\%$ acid?

**(A)** $10$ &emsp; **(B)** $12$ &emsp; **(C)** $15$ &emsp; **(D)** $18$ &emsp; **(E)** $20$

**A1.2** · Tier 2 (Core, ≈ #11–18)

Pipes A and B together fill a tank in $6$ hours. Pipes B and C together fill it in $10$ hours. Pipes A and C together fill it in $7.5$ hours. How many hours would pipe A alone take to fill the tank?

**(A)** $6$ &emsp; **(B)** $\frac{15}{2}$ &emsp; **(C)** $8$ &emsp; **(D)** $9$ &emsp; **(E)** $10$

**A1.3** · Tier 3 (Stretch, ≈ #19–25)

An escalator moves down at a constant speed. Ann walks down it at a steady pace and takes $30$ steps from top to bottom. Ben walks down the same escalator taking steps twice as fast as Ann, and he takes $40$ steps from top to bottom. How many steps are visible on the escalator when it is stopped?

**(A)** $54$ &emsp; **(B)** $60$ &emsp; **(C)** $64$ &emsp; **(D)** $70$ &emsp; **(E)** $72$

### A2 · Quadratics & Polynomials

*Key idea:* Use relations among the roots (Vieta's formulas) and the Remainder Theorem instead of finding the roots.

**A2.1** · Tier 1 (Warm-up, ≈ #1–10)

Let $r$ and $s$ be the roots of $x^2 - 7x + 3 = 0$. What is $r^2 + s^2$?

**(A)** $37$ &emsp; **(B)** $40$ &emsp; **(C)** $41$ &emsp; **(D)** $43$ &emsp; **(E)** $49$

**A2.2** · Tier 2 (Core, ≈ #11–18)

When the polynomial $P(x)$ is divided by $x-1$, the remainder is $5$. When $P(x)$ is divided by $x+2$, the remainder is $-4$. What is the remainder when $P(x)$ is divided by $x^2+x-2$?

**(A)** $x+4$ &emsp; **(B)** $2x+3$ &emsp; **(C)** $3x-2$ &emsp; **(D)** $-3x+8$ &emsp; **(E)** $3x+2$

**A2.3** · Tier 3 (Stretch, ≈ #19–25)

The polynomial $x^3 - 14x^2 + bx - 64$ has three positive real roots that form a geometric sequence. What is $b$?

**(A)** $40$ &emsp; **(B)** $44$ &emsp; **(C)** $48$ &emsp; **(D)** $52$ &emsp; **(E)** $56$

### A3 · Functions

*Key idea:* Evaluate compositions from the inside out, substitute to turn a functional equation into a system, and work out what a recursive rule actually computes.

**A3.1** · Tier 1 (Warm-up, ≈ #1–10)

Let $f(x) = 2x+3$ and $g(x) = x^2 - 1$. What is $f(g(3)) - g(f(1))$?

**(A)** $-7$ &emsp; **(B)** $-5$ &emsp; **(C)** $-3$ &emsp; **(D)** $3$ &emsp; **(E)** $5$

**A3.2** · Tier 2 (Core, ≈ #11–18)

A function $f$ satisfies $f(x) + 2f(1-x) = 3x^2$ for all real numbers $x$. What is $f(3)$?

**(A)** $-1$ &emsp; **(B)** $1$ &emsp; **(C)** $3$ &emsp; **(D)** $7$ &emsp; **(E)** $9$

**A3.3** · Tier 3 (Stretch, ≈ #19–25)

A function $f$ on the positive integers satisfies $f(1)=1$, $f(2n)=f(n)$, and $f(2n+1)=f(n)+1$ for every positive integer $n$. For how many integers $n$ with $1 \le n \le 100$ is $f(n)=3$?

**(A)** $20$ &emsp; **(B)** $28$ &emsp; **(C)** $30$ &emsp; **(D)** $33$ &emsp; **(E)** $35$

### A4 · Sequences & Series

*Key idea:* Find the common difference or ratio, telescope with partial fractions, and sum geometric series with $\frac{a}{1-r}$.

**A4.1** · Tier 1 (Warm-up, ≈ #1–10)

The $5$th term of an arithmetic sequence is $23$, and the $12$th term is $58$. What is the $20$th term?

**(A)** $88$ &emsp; **(B)** $90$ &emsp; **(C)** $93$ &emsp; **(D)** $96$ &emsp; **(E)** $98$

**A4.2** · Tier 2 (Core, ≈ #11–18)

What is $\dfrac{1}{1\cdot3} + \dfrac{1}{3\cdot5} + \dfrac{1}{5\cdot7} + \cdots + \dfrac{1}{49\cdot51}$?

**(A)** $\frac{24}{49}$ &emsp; **(B)** $\frac{49}{100}$ &emsp; **(C)** $\frac{25}{51}$ &emsp; **(D)** $\frac12$ &emsp; **(E)** $\frac{26}{51}$

**A4.3** · Tier 3 (Stretch, ≈ #19–25)

An infinite geometric series has sum $12$. The series formed by squaring each of its terms has sum $48$. What is the first term of the original series?

**(A)** $4$ &emsp; **(B)** $6$ &emsp; **(C)** $8$ &emsp; **(D)** $9$ &emsp; **(E)** $12$

### A5 · Exponents, Radicals & Logarithms

*Key idea:* Rewrite in a common base, denest radicals by matching $(a+b\sqrt{k})^2$, and turn logarithms into exponents.

**A5.1** · Tier 1 (Warm-up, ≈ #1–10)

If $2^x = 5$, what is $4^{x+1}$?

**(A)** $20$ &emsp; **(B)** $25$ &emsp; **(C)** $50$ &emsp; **(D)** $100$ &emsp; **(E)** $125$

**A5.2** · Tier 2 (Core, ≈ #11–18)

What is $\sqrt{11+6\sqrt2} - \sqrt{11-6\sqrt2}$?

**(A)** $2\sqrt2$ &emsp; **(B)** $3$ &emsp; **(C)** $2\sqrt3$ &emsp; **(D)** $4$ &emsp; **(E)** $6$

**A5.3** · Tier 3 (Stretch, ≈ #19–25)

Positive real numbers $a$ and $b$ satisfy $ab = 81$, $a > b$, and $\log_a b + \log_b a = \dfrac{10}{3}$. What is $a$?

**(A)** $3$ &emsp; **(B)** $9$ &emsp; **(C)** $12$ &emsp; **(D)** $18$ &emsp; **(E)** $27$

### A6 · Inequalities & Optimization

*Key idea:* Complete the square, use AM–GM, or turn "largest possible" into "when does a real solution exist?"

**A6.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the minimum value of $x^2 + y^2 - 6x + 4y + 20$ over all real numbers $x$ and $y$?

**(A)** $7$ &emsp; **(B)** $9$ &emsp; **(C)** $11$ &emsp; **(D)** $16$ &emsp; **(E)** $20$

**A6.2** · Tier 2 (Core, ≈ #11–18)

Positive real numbers $x$ and $y$ satisfy $xy = 12$. What is the minimum possible value of $3x + 4y$?

**(A)** $14$ &emsp; **(B)** $16$ &emsp; **(C)** $20$ &emsp; **(D)** $24$ &emsp; **(E)** $28$

**A6.3** · Tier 3 (Stretch, ≈ #19–25)

Real numbers $x, y, z$ satisfy $x+y+z = 6$ and $x^2+y^2+z^2 = 14$. What is the largest possible value of $z$?

**(A)** $3$ &emsp; **(B)** $2+\frac{2\sqrt3}{3}$ &emsp; **(C)** $2+\sqrt3$ &emsp; **(D)** $4$ &emsp; **(E)** $2+\sqrt6$

### A7 · Absolute Value & Floor

*Key idea:* Split into cases at the breakpoints. For $\lfloor x\rfloor$, set $n = \lfloor x\rfloor$ and use $n \le x < n+1$.

**A7.1** · Tier 1 (Warm-up, ≈ #1–10)

How many integers $x$ satisfy $|2x - 7| < 9$?

**(A)** $8$ &emsp; **(B)** $9$ &emsp; **(C)** $10$ &emsp; **(D)** $16$ &emsp; **(E)** $17$

**A7.2** · Tier 2 (Core, ≈ #11–18)

What is the area of the region of points $(x, y)$ in the coordinate plane that satisfy $|x| + |2y| \le 6$?

**(A)** $12$ &emsp; **(B)** $18$ &emsp; **(C)** $24$ &emsp; **(D)** $30$ &emsp; **(E)** $36$

**A7.3** · Tier 3 (Stretch, ≈ #19–25)

How many real numbers $x$ satisfy $x^2 - 5\lfloor x\rfloor + 4 = 0$? (Here $\lfloor x\rfloor$ is the greatest integer less than or equal to $x$.)

**(A)** $1$ &emsp; **(B)** $2$ &emsp; **(C)** $3$ &emsp; **(D)** $4$ &emsp; **(E)** $5$

## Number Theory

### N1 · Divisors & Prime Factorization

*Key idea:* Factor into primes first. Divisor counts, factorial exponents (Legendre's formula), and divisor products all follow from the exponents.

**N1.1** · Tier 1 (Warm-up, ≈ #1–10)

How many positive divisors does $360$ have?

**(A)** $18$ &emsp; **(B)** $20$ &emsp; **(C)** $22$ &emsp; **(D)** $24$ &emsp; **(E)** $30$

**N1.2** · Tier 2 (Core, ≈ #11–18)

What is the largest integer $k$ such that $12^k$ divides $30!$?

**(A)** $10$ &emsp; **(B)** $12$ &emsp; **(C)** $13$ &emsp; **(D)** $14$ &emsp; **(E)** $15$

**N1.3** · Tier 3 (Stretch, ≈ #19–25)

The product of all the positive divisors of a positive integer $n$ is $2^{30}\cdot 3^{15}$. How many positive divisors does $n$ have?

**(A)** $10$ &emsp; **(B)** $12$ &emsp; **(C)** $15$ &emsp; **(D)** $18$ &emsp; **(E)** $20$

### N2 · GCD & LCM

*Key idea:* Write $a = gx$ and $b = gy$ with $\gcd(x, y) = 1$, and use the Euclidean algorithm: $\gcd(a, b) = \gcd(a, b - ka)$.

**N2.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the smallest integer greater than $1$ that leaves a remainder of $1$ when divided by each of $4$, $5$, and $6$?

**(A)** $61$ &emsp; **(B)** $91$ &emsp; **(C)** $121$ &emsp; **(D)** $181$ &emsp; **(E)** $241$

**N2.2** · Tier 2 (Core, ≈ #11–18)

Positive integers $a < b$ satisfy $\gcd(a,b) = 12$ and $\operatorname{lcm}(a,b) = 360$. How many such pairs $(a, b)$ are there?

**(A)** $4$ &emsp; **(B)** $6$ &emsp; **(C)** $8$ &emsp; **(D)** $12$ &emsp; **(E)** $16$

**N2.3** · Tier 3 (Stretch, ≈ #19–25)

What is the largest possible value of $\gcd\!\left(n^2+3,\ (n+1)^2+3\right)$ as $n$ ranges over the positive integers?

**(A)** $1$ &emsp; **(B)** $3$ &emsp; **(C)** $4$ &emsp; **(D)** $7$ &emsp; **(E)** $13$

### N3 · Modular Arithmetic

*Key idea:* Reduce early and often. Powers cycle. Combine congruences one at a time (Chinese Remainder Theorem), and test residues instead of numbers.

**N3.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the units digit of $7^{2026}$?

**(A)** $1$ &emsp; **(B)** $3$ &emsp; **(C)** $5$ &emsp; **(D)** $7$ &emsp; **(E)** $9$

**N3.2** · Tier 2 (Core, ≈ #11–18)

What is the smallest positive integer that leaves a remainder of $2$ when divided by $3$, a remainder of $3$ when divided by $5$, and a remainder of $4$ when divided by $7$?

**(A)** $23$ &emsp; **(B)** $38$ &emsp; **(C)** $53$ &emsp; **(D)** $68$ &emsp; **(E)** $158$

**N3.3** · Tier 3 (Stretch, ≈ #19–25)

For how many integers $n$ with $1 \le n \le 2026$ is $n^2 + n + 1$ divisible by $7$?

**(A)** $289$ &emsp; **(B)** $290$ &emsp; **(C)** $577$ &emsp; **(D)** $578$ &emsp; **(E)** $579$

### N4 · Bases & Digits

*Key idea:* Expand place values into an equation, like $\underline{a}\,\underline{b}\,\underline{c}_{\,k} = ak^2 + bk + c$, and remember that every digit is less than the base.

**N4.1** · Tier 1 (Warm-up, ≈ #1–10)

What is $2026$ written in base $8$?

**(A)** $2573_8$ &emsp; **(B)** $3572_8$ &emsp; **(C)** $3725_8$ &emsp; **(D)** $3752_8$ &emsp; **(E)** $3762_8$

**N4.2** · Tier 2 (Core, ≈ #11–18)

In base $b$, the multiplication $52_b \times 3 = 176_b$ is correct. What is $b$?

**(A)** $7$ &emsp; **(B)** $8$ &emsp; **(C)** $9$ &emsp; **(D)** $11$ &emsp; **(E)** $12$

**N4.3** · Tier 3 (Stretch, ≈ #19–25)

A positive integer $N$ has three digits $\underline{a}\,\underline{b}\,\underline{c}$ when written in base $7$, and the same digits in reverse order, $\underline{c}\,\underline{b}\,\underline{a}$, when written in base $9$. What is $N$?

**(A)** $248$ &emsp; **(B)** $254$ &emsp; **(C)** $286$ &emsp; **(D)** $300$ &emsp; **(E)** $312$

### N5 · Integer Equations

*Key idea:* Use divisibility, factoring (Simon's Favorite Factoring Trick), difference of squares, and bounds to cut the search down to finitely many cases.

**N5.1** · Tier 1 (Warm-up, ≈ #1–10)

How many ordered pairs of positive integers $(x, y)$ satisfy $3x + 5y = 100$?

**(A)** $5$ &emsp; **(B)** $6$ &emsp; **(C)** $7$ &emsp; **(D)** $8$ &emsp; **(E)** $9$

**N5.2** · Tier 2 (Core, ≈ #11–18)

How many ordered pairs of positive integers $(x, y)$ satisfy $\dfrac1x + \dfrac1y = \dfrac16$?

**(A)** $9$ &emsp; **(B)** $10$ &emsp; **(C)** $12$ &emsp; **(D)** $16$ &emsp; **(E)** $18$

**N5.3** · Tier 3 (Stretch, ≈ #19–25)

For how many integers $n$ (positive, negative, or zero) is $n^2 + 20n + 4$ a perfect square?

**(A)** $4$ &emsp; **(B)** $6$ &emsp; **(C)** $8$ &emsp; **(D)** $10$ &emsp; **(E)** $12$

## Counting & Probability

### C1 · Permutations & Combinations

*Key idea:* Multiply independent choices. Divide out orderings that don't matter, such as repeated letters.

**C1.1** · Tier 1 (Warm-up, ≈ #1–10)

A club has $8$ members. In how many ways can it choose a president, a vice-president, and a treasurer, if no one may hold two offices?

**(A)** $56$ &emsp; **(B)** $112$ &emsp; **(C)** $168$ &emsp; **(D)** $336$ &emsp; **(E)** $512$

**C1.2** · Tier 2 (Core, ≈ #11–18)

How many distinct arrangements of the letters in the word BANANAS are there?

**(A)** $210$ &emsp; **(B)** $420$ &emsp; **(C)** $840$ &emsp; **(D)** $1260$ &emsp; **(E)** $2520$

**C1.3** · Tier 3 (Stretch, ≈ #19–25)

Three distinct vertices of a regular $12$-gon are chosen. How many of the $\binom{12}{3} = 220$ possible choices form an obtuse triangle?

**(A)** $100$ &emsp; **(B)** $110$ &emsp; **(C)** $120$ &emsp; **(D)** $132$ &emsp; **(E)** $160$

### C2 · Complementary Counting & Inclusion–Exclusion

*Key idea:* Count what you don't want and subtract it from the total. When sets overlap, add and subtract the overlaps in turn.

**C2.1** · Tier 1 (Warm-up, ≈ #1–10)

How many integers from $1$ to $100$, inclusive, are divisible by $2$ or $3$?

**(A)** $50$ &emsp; **(B)** $63$ &emsp; **(C)** $66$ &emsp; **(D)** $67$ &emsp; **(E)** $83$

**C2.2** · Tier 2 (Core, ≈ #11–18)

How many four-digit positive integers have at least one digit equal to $7$?

**(A)** $2916$ &emsp; **(B)** $3168$ &emsp; **(C)** $3240$ &emsp; **(D)** $3439$ &emsp; **(E)** $3600$

**C2.3** · Tier 3 (Stretch, ≈ #19–25)

Four married couples sit in a row of $8$ chairs. In how many seatings does no couple sit in adjacent chairs?

**(A)** $10080$ &emsp; **(B)** $11520$ &emsp; **(C)** $12960$ &emsp; **(D)** $13440$ &emsp; **(E)** $13824$

### C3 · Stars & Bars

*Key idea:* For identical objects in distinct boxes, transform each constraint (at least 1, odd, at most 9) until you have a plain sum of nonnegative integers.

**C3.1** · Tier 1 (Warm-up, ≈ #1–10)

In how many ways can $10$ identical candies be given to $3$ children so that each child gets at least one candy?

**(A)** $36$ &emsp; **(B)** $45$ &emsp; **(C)** $55$ &emsp; **(D)** $66$ &emsp; **(E)** $72$

**C3.2** · Tier 2 (Core, ≈ #11–18)

How many ordered quadruples $(a, b, c, d)$ of positive odd integers satisfy $a + b + c + d = 20$?

**(A)** $84$ &emsp; **(B)** $120$ &emsp; **(C)** $126$ &emsp; **(D)** $150$ &emsp; **(E)** $165$

**C3.3** · Tier 3 (Stretch, ≈ #19–25)

How many four-digit positive integers have digits that sum to $20$?

**(A)** $561$ &emsp; **(B)** $597$ &emsp; **(C)** $615$ &emsp; **(D)** $633$ &emsp; **(E)** $670$

### C4 · Casework

*Key idea:* Split on the one feature that changes the count, such as a digit, the longest side, or a particular chair. Count each case, then add.

**C4.1** · Tier 1 (Warm-up, ≈ #1–10)

How many three-digit even numbers have three different digits?

**(A)** $256$ &emsp; **(B)** $288$ &emsp; **(C)** $300$ &emsp; **(D)** $320$ &emsp; **(E)** $328$

**C4.2** · Tier 2 (Core, ≈ #11–18)

How many non-congruent triangles with integer side lengths have perimeter $20$?

**(A)** $8$ &emsp; **(B)** $9$ &emsp; **(C)** $10$ &emsp; **(D)** $12$ &emsp; **(E)** $14$

**C4.3** · Tier 3 (Stretch, ≈ #19–25)

Twelve chairs are arranged in a circle. In how many ways can $4$ of the chairs be chosen so that no two chosen chairs are next to each other?

**(A)** $70$ &emsp; **(B)** $84$ &emsp; **(C)** $105$ &emsp; **(D)** $126$ &emsp; **(E)** $140$

### C5 · Recursion

*Key idea:* Define $a_n$, sort the objects by their last step, and build up from small cases.

**C5.1** · Tier 1 (Warm-up, ≈ #1–10)

Ana climbs a staircase of $10$ steps, taking either $1$ or $2$ steps at a time. In how many different ways can she reach the top?

**(A)** $55$ &emsp; **(B)** $89$ &emsp; **(C)** $144$ &emsp; **(D)** $512$ &emsp; **(E)** $1024$

**C5.2** · Tier 2 (Core, ≈ #11–18)

How many strings of $8$ letters, each letter A, B, or C, contain no two consecutive A's?

**(A)** $2816$ &emsp; **(B)** $3344$ &emsp; **(C)** $3528$ &emsp; **(D)** $4096$ &emsp; **(E)** $6561$

**C5.3** · Tier 3 (Stretch, ≈ #19–25)

A bug starts at vertex $A$ of triangle $ABC$. Each minute it crawls along an edge to one of the other two vertices. How many of the $2^8$ possible $8$-minute routes end back at $A$?

**(A)** $42$ &emsp; **(B)** $64$ &emsp; **(C)** $84$ &emsp; **(D)** $85$ &emsp; **(E)** $86$

### C6 · Probability

*Key idea:* Count equally likely outcomes. For "given that" problems, shrink the sample space and reweight (Bayes' rule).

**C6.1** · Tier 1 (Warm-up, ≈ #1–10)

Two fair six-sided dice are rolled. What is the probability that the sum is $8$?

**(A)** $\frac19$ &emsp; **(B)** $\frac{5}{36}$ &emsp; **(C)** $\frac16$ &emsp; **(D)** $\frac{7}{36}$ &emsp; **(E)** $\frac14$

**C6.2** · Tier 2 (Core, ≈ #11–18)

A bag holds $5$ red marbles and $3$ blue marbles. Three marbles are drawn at random without replacement. What is the probability that exactly two of them are red?

**(A)** $\frac{15}{56}$ &emsp; **(B)** $\frac{5}{14}$ &emsp; **(C)** $\frac38$ &emsp; **(D)** $\frac{15}{28}$ &emsp; **(E)** $\frac58$

**C6.3** · Tier 3 (Stretch, ≈ #19–25)

A jar holds four coins: one with heads on both sides, one with tails on both sides, and two fair coins. A coin is drawn at random and flipped twice, landing heads both times. If the same coin is flipped a third time, what is the probability that it lands heads?

**(A)** $\frac23$ &emsp; **(B)** $\frac34$ &emsp; **(C)** $\frac79$ &emsp; **(D)** $\frac56$ &emsp; **(E)** $\frac78$

### C7 · Geometric Probability

*Key idea:* Represent the random choices as a point in a region. The probability is the favorable area divided by the total area.

**C7.1** · Tier 1 (Warm-up, ≈ #1–10)

A point is chosen at random inside a square of side length $2$. What is the probability that it is within distance $1$ of the center of the square?

**(A)** $\frac{\pi}{16}$ &emsp; **(B)** $\frac{\pi}{8}$ &emsp; **(C)** $\frac12$ &emsp; **(D)** $\frac{\pi}{6}$ &emsp; **(E)** $\frac{\pi}{4}$

**C7.2** · Tier 2 (Core, ≈ #11–18)

Two friends each arrive at a café at a random time between 1:00 and 2:00, independently. Each waits up to $15$ minutes for the other, so they meet exactly when their arrival times differ by at most $15$ minutes. What is the probability that they meet?

**(A)** $\frac14$ &emsp; **(B)** $\frac38$ &emsp; **(C)** $\frac{7}{16}$ &emsp; **(D)** $\frac12$ &emsp; **(E)** $\frac{9}{16}$

**C7.3** · Tier 3 (Stretch, ≈ #19–25)

Numbers $x$ and $y$ are chosen independently and uniformly at random from the interval $[0, 1]$. What is the probability that $x$, $y$, and $1$ are the side lengths of an obtuse triangle?

**(A)** $\frac{4-\pi}{4}$ &emsp; **(B)** $\frac14$ &emsp; **(C)** $\frac{\pi-2}{4}$ &emsp; **(D)** $\frac{\pi}{8}$ &emsp; **(E)** $\frac{\pi-1}{4}$

### C8 · Expected Value

*Key idea:* Weight each outcome by its probability, use linearity of expectation (add up the expectations of simple indicators), or set up equations over states.

**C8.1** · Tier 1 (Warm-up, ≈ #1–10)

A fair six-sided die is rolled once, and you win $n^2$ dollars, where $n$ is the number rolled. What is the expected value of your winnings, in dollars?

**(A)** $\frac{49}{4}$ &emsp; **(B)** $15$ &emsp; **(C)** $\frac{91}{6}$ &emsp; **(D)** $\frac{31}{2}$ &emsp; **(E)** $18$

**C8.2** · Tier 2 (Core, ≈ #11–18)

Five boys and five girls stand in a line in random order. What is the expected number of pairs of neighbors that consist of one boy and one girl?

**(A)** $4$ &emsp; **(B)** $\frac92$ &emsp; **(C)** $5$ &emsp; **(D)** $\frac{11}{2}$ &emsp; **(E)** $6$

**C8.3** · Tier 3 (Stretch, ≈ #19–25)

A fair coin is flipped repeatedly until the pattern heads, tails, heads (HTH) appears in three consecutive flips. What is the expected number of flips?

**(A)** $6$ &emsp; **(B)** $7$ &emsp; **(C)** $8$ &emsp; **(D)** $9$ &emsp; **(E)** $10$

## Geometry

### G1 · Angle Chasing

*Key idea:* Label one unknown angle and propagate it with isosceles triangles, exterior angles, polygon angle sums, and symmetry.

**G1.1** · Tier 1 (Warm-up, ≈ #1–10)

Each interior angle of a regular polygon measures $156^\circ$. How many sides does the polygon have?

**(A)** $15$ &emsp; **(B)** $16$ &emsp; **(C)** $18$ &emsp; **(D)** $20$ &emsp; **(E)** $24$

**G1.2** · Tier 2 (Core, ≈ #11–18)

In triangle $ABC$, $AB = AC$. Point $D$ lies on side $\overline{AC}$ so that $AD = BD = BC$. What is the degree measure of $\angle BAC$?

**(A)** $30$ &emsp; **(B)** $32$ &emsp; **(C)** $36$ &emsp; **(D)** $40$ &emsp; **(E)** $45$

**G1.3** · Tier 3 (Stretch, ≈ #19–25)

Regular pentagon $ABCDE$ has an equilateral triangle $ABF$ drawn inside it. What is the degree measure of $\angle EFD$?

**(A)** $72$ &emsp; **(B)** $78$ &emsp; **(C)** $80$ &emsp; **(D)** $84$ &emsp; **(E)** $90$

### G2 · Right Triangles

*Key idea:* Look for Pythagorean triples and the $45$-$45$-$90$ and $30$-$60$-$90$ ratios. Drop an altitude to create right triangles.

**G2.1** · Tier 1 (Warm-up, ≈ #1–10)

A $25$-foot ladder leans against a vertical wall with its foot $7$ feet from the wall. The top of the ladder slides $4$ feet down the wall. How many feet does the foot of the ladder slide away from the wall?

**(A)** $4$ &emsp; **(B)** $5$ &emsp; **(C)** $6$ &emsp; **(D)** $8$ &emsp; **(E)** $9$

**G2.2** · Tier 2 (Core, ≈ #11–18)

In triangle $ABC$, $\angle B = 45^\circ$, $\angle C = 30^\circ$, and $AB = 6\sqrt2$. What is $BC$?

**(A)** $12$ &emsp; **(B)** $6+6\sqrt2$ &emsp; **(C)** $6+6\sqrt3$ &emsp; **(D)** $12\sqrt2$ &emsp; **(E)** $18$

**G2.3** · Tier 3 (Stretch, ≈ #19–25)

Rectangle $ABCD$ has $AB = 8$ and $BC = 6$. The rectangle is folded so that vertex $A$ lands on vertex $C$. What is the length of the crease?

**(A)** $7$ &emsp; **(B)** $\frac{15}{2}$ &emsp; **(C)** $8$ &emsp; **(D)** $\frac{25}{3}$ &emsp; **(E)** $9$

### G3 · Similar Triangles & Area Ratios

*Key idea:* Parallel lines create similar triangles. Areas scale with the square of the ratio, and triangles with the same height compare by their bases.

**G3.1** · Tier 1 (Warm-up, ≈ #1–10)

At the same time of day, a $6$-foot-tall person casts a $4$-foot shadow and a tree casts a $30$-foot shadow. How tall is the tree, in feet?

**(A)** $45$ &emsp; **(B)** $48$ &emsp; **(C)** $50$ &emsp; **(D)** $54$ &emsp; **(E)** $60$

**G3.2** · Tier 2 (Core, ≈ #11–18)

In triangle $ABC$, point $D$ lies on $\overline{AB}$ with $AD:DB = 2:3$, and point $E$ lies on $\overline{AC}$ with $AE:EC = 2:3$. The area of triangle $ABC$ is $50$. What is the area of quadrilateral $DBCE$?

**(A)** $30$ &emsp; **(B)** $32$ &emsp; **(C)** $40$ &emsp; **(D)** $42$ &emsp; **(E)** $45$

**G3.3** · Tier 3 (Stretch, ≈ #19–25)

Triangle $ABC$ has area $24$. Point $D$ lies on $\overline{BC}$ with $BD:DC = 1:2$, and $E$ is the midpoint of $\overline{AD}$. Line $BE$ meets $\overline{AC}$ at $F$. What is the area of quadrilateral $EDCF$?

**(A)** $8$ &emsp; **(B)** $10$ &emsp; **(C)** $12$ &emsp; **(D)** $13$ &emsp; **(E)** $14$

### G4 · Circles

*Key idea:* Inscribed angles on the same arc are equal. Use power of a point. The center lies on the perpendicular bisector of every chord.

**G4.1** · Tier 1 (Warm-up, ≈ #1–10)

Points $A, B, C, D$ lie on a circle in that order. Chords $\overline{AC}$ and $\overline{BD}$ meet at $P$. If $\angle BAC = 30^\circ$ and $\angle ACD = 50^\circ$, what is $\angle BPC$?

**(A)** $80$ &emsp; **(B)** $85$ &emsp; **(C)** $90$ &emsp; **(D)** $100$ &emsp; **(E)** $110$

**G4.2** · Tier 2 (Core, ≈ #11–18)

From a point $P$ outside a circle, a tangent segment $\overline{PT}$ has length $12$. The line through $P$ and the center of the circle meets the circle first at a point $A$ with $PA = 8$. What is the radius of the circle?

**(A)** $5$ &emsp; **(B)** $6$ &emsp; **(C)** $8$ &emsp; **(D)** $9$ &emsp; **(E)** $10$

**G4.3** · Tier 3 (Stretch, ≈ #19–25)

Two chords of a circle are perpendicular and intersect at $P$. One chord is split by $P$ into segments of lengths $2$ and $6$, and the other into segments of lengths $3$ and $4$. What is the radius of the circle?

**(A)** $\frac72$ &emsp; **(B)** $4$ &emsp; **(C)** $\frac{\sqrt{65}}{2}$ &emsp; **(D)** $\sqrt{17}$ &emsp; **(E)** $\frac92$

### G5 · Areas

*Key idea:* Decompose or subtract. Split regular polygons into triangles, treat odd shapes as a box minus corners, and treat curved regions as sectors and triangles.

**G5.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the area of a regular hexagon with side length $4$?

**(A)** $24$ &emsp; **(B)** $16\sqrt3$ &emsp; **(C)** $24\sqrt3$ &emsp; **(D)** $32\sqrt3$ &emsp; **(E)** $48\sqrt3$

**G5.2** · Tier 2 (Core, ≈ #11–18)

Rectangle $ABCD$ has $AB = 10$ and $BC = 6$. Let $M$ be the midpoint of $\overline{BC}$, and let $N$ be the midpoint of $\overline{CD}$. What is the area of triangle $AMN$?

**(A)** $20$ &emsp; **(B)** $\frac{45}{2}$ &emsp; **(C)** $24$ &emsp; **(D)** $25$ &emsp; **(E)** $30$

**G5.3** · Tier 3 (Stretch, ≈ #19–25)

Square $ABCD$ has side length $10$. Two quarter circles of radius $10$ are drawn inside the square, one centered at $A$ and one centered at $B$. What is the area of the region inside the square that lies inside both quarter circles?

**(A)** $\frac{100\pi}{3}-50\sqrt3$ &emsp; **(B)** $\frac{50\pi}{3}-\frac{25\sqrt3}{2}$ &emsp; **(C)** $\frac{50\pi}{3}$ &emsp; **(D)** $\frac{100\pi}{3}-25\sqrt3$ &emsp; **(E)** $50\pi-50\sqrt3$

### G6 · Coordinate Geometry

*Key idea:* Use slopes and intercepts, the shoelace formula, and reflections that turn a bent path into a straight line.

**G6.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the $y$-intercept of the line through $(2, 5)$ and $(6, -3)$?

**(A)** $1$ &emsp; **(B)** $3$ &emsp; **(C)** $5$ &emsp; **(D)** $7$ &emsp; **(E)** $9$

**G6.2** · Tier 2 (Core, ≈ #11–18)

What is the area of the triangle with vertices $(1, 2)$, $(7, 5)$, and $(4, 9)$?

**(A)** $15$ &emsp; **(B)** $\frac{33}{2}$ &emsp; **(C)** $18$ &emsp; **(D)** $21$ &emsp; **(E)** $33$

**G6.3** · Tier 3 (Stretch, ≈ #19–25)

An ant starts at $(3, 1)$. It walks in a straight line to a point on the $x$-axis, then in a straight line to a point on the $y$-axis, then in a straight line to $(2, 5)$. What is the shortest possible total length of its path?

**(A)** $5\sqrt2$ &emsp; **(B)** $\sqrt{61}$ &emsp; **(C)** $8$ &emsp; **(D)** $\sqrt{65}$ &emsp; **(E)** $\sqrt{74}$

### G7 · 3D Geometry

*Key idea:* Use the 3D Pythagorean theorem and similar solids (volume scales with the cube of the ratio). Coordinates make cross-sections manageable.

**G7.1** · Tier 1 (Warm-up, ≈ #1–10)

What is the length of a space diagonal of a $3 \times 4 \times 12$ rectangular box?

**(A)** $13$ &emsp; **(B)** $14$ &emsp; **(C)** $15$ &emsp; **(D)** $16$ &emsp; **(E)** $19$

**G7.2** · Tier 2 (Core, ≈ #11–18)

A cylindrical glass with radius $3$ cm and height $8$ cm is full of water. All of the water is poured into an empty cone-shaped cup, held vertex down, whose height and top radius are both $9$ cm. How deep, in cm, is the water in the cup?

**(A)** $4$ &emsp; **(B)** $5$ &emsp; **(C)** $6$ &emsp; **(D)** $7$ &emsp; **(E)** $8$

**G7.3** · Tier 3 (Stretch, ≈ #19–25)

A cube has edge length $2$. A plane passes through the center of the cube and is perpendicular to one of its space diagonals. What is the area of the cross-section?

**(A)** $2\sqrt3$ &emsp; **(B)** $3\sqrt2$ &emsp; **(C)** $3\sqrt3$ &emsp; **(D)** $4\sqrt2$ &emsp; **(E)** $6$

## Statistics & Logic

### S1 · Mean, Median & Mode

*Key idea:* Work with totals instead of averages. For median and mode questions, write out the sorted list and push the values to extremes.

**S1.1** · Tier 1 (Warm-up, ≈ #1–10)

The mean of five numbers is $12$. When a sixth number is added, the mean of all six numbers is $13$. What is the sixth number?

**(A)** $13$ &emsp; **(B)** $15$ &emsp; **(C)** $17$ &emsp; **(D)** $18$ &emsp; **(E)** $20$

**S1.2** · Tier 2 (Core, ≈ #11–18)

A list of seven positive integers has median $5$, a unique mode of $8$, and mean $6$. What is the largest possible value of the largest number in the list?

**(A)** $15$ &emsp; **(B)** $16$ &emsp; **(C)** $17$ &emsp; **(D)** $18$ &emsp; **(E)** $20$

**S1.3** · Tier 3 (Stretch, ≈ #19–25)

When the largest number is removed from a list of numbers, the mean of the list decreases by $2$. When instead the smallest number is removed, the mean increases by $3$. The largest number is $45$ more than the smallest. How many numbers are in the list?

**(A)** $8$ &emsp; **(B)** $9$ &emsp; **(C)** $10$ &emsp; **(D)** $12$ &emsp; **(E)** $15$

### L1 · Logic, Invariants & Games

*Key idea:* Test cases until one survives, find a quantity that never changes, or work backward from the end of a game.

**L1.1** · Tier 1 (Warm-up, ≈ #1–10)

Each of three people, A, B, and C, is either a knight, who always tells the truth, or a knave, who always lies. A says, “Exactly one of us is a knave.” B says, “Exactly two of us are knaves.” C says, “All three of us are knaves.” How many of the three are knights?

**(A)** $0$ &emsp; **(B)** $1$ &emsp; **(C)** $2$ &emsp; **(D)** $3$ &emsp; **(E)** Cannot be determined

**L1.2** · Tier 2 (Core, ≈ #11–18)

The integers $1, 2, 3, \dots, 10$ are written on a board. A move consists of erasing two numbers $a$ and $b$ and writing $|a - b|$ in their place. After $9$ moves a single number remains. Which of the following could it be?

**(A)** $0$ &emsp; **(B)** $2$ &emsp; **(C)** $4$ &emsp; **(D)** $7$ &emsp; **(E)** $10$

**L1.3** · Tier 3 (Stretch, ≈ #19–25)

Two players take turns removing stones from a pile. On each turn a player must remove $1$, $3$, or $4$ stones, and the player who takes the last stone wins. For how many starting pile sizes $N$ with $1 \le N \le 50$ can the first player guarantee a win?

**(A)** $28$ &emsp; **(B)** $30$ &emsp; **(C)** $32$ &emsp; **(D)** $34$ &emsp; **(E)** $36$

### L2 · Pigeonhole Principle

*Key idea:* To guarantee something, identify the boxes and count the objects. Then show that one fewer object is not enough.

**L2.1** · Tier 1 (Warm-up, ≈ #1–10)

A drawer contains $10$ red socks, $8$ blue socks, and $6$ green socks. Taking socks out in the dark, what is the smallest number you must take to be sure of having at least $3$ socks of the same color?

**(A)** $7$ &emsp; **(B)** $9$ &emsp; **(C)** $12$ &emsp; **(D)** $19$ &emsp; **(E)** $21$

**L2.2** · Tier 2 (Core, ≈ #11–18)

What is the smallest number of integers that must be chosen from $\lbrace 1, 2, 3, \dots, 20\rbrace$ to guarantee that two of the chosen integers have a sum of $21$?

**(A)** $10$ &emsp; **(B)** $11$ &emsp; **(C)** $12$ &emsp; **(D)** $20$ &emsp; **(E)** $21$

**L2.3** · Tier 3 (Stretch, ≈ #19–25)

What is the smallest $n$ such that every $n$-element subset of $\lbrace 1, 2, 3, \dots, 30\rbrace$ contains two different numbers, one of which divides the other?

**(A)** $10$ &emsp; **(B)** $11$ &emsp; **(C)** $15$ &emsp; **(D)** $16$ &emsp; **(E)** $20$
