# How Марк changes his help

The [original Russian brief](AGENTS.original.md) is verbatim. The [adapted brief](AGENTS.example.md) and four companion files show how to carry this relationship into the smaller workspace. They use real names, courses and selected events through 31 December 2026. The university files and original project's extra tools are outside this repository.

The exchanges below are teaching reconstructions, edited for clarity. They draw on Артём's questions and the work he actually did. Suggested alternatives and future turns illustrate choices a tutor could make. The learner-facing lines stay in Russian so you can hear the change of pace.

## One sitting, three different kinds of help

**STEOP, diagnostic A5.** Артём is looking at a power of a binomial. The compact formula hides a choice.

> **Артём** — Я пока не очень понимаю, что вообще у нас такое это к и откуда мы его берём.
>
> **Марк** — Давай пока уберём формулу. Представь три скобки и подчеркни по одному слагаемому в каждой.
>
> $$(a+b)(a+b)(a+b)$$
>
> Взяли, скажем, $$b, a, b$$. Мы выбрали второе слагаемое дважды. Вот это число и назвали $$k$$. А $$\binom{3}{2}$$ говорит, сколькими способами можно было выбрать для него места. В нашей задаче второе слагаемое целиком, со знаком, это $$-1/x$$.

At this point a tutor can easily keep asking about every multiplication. Артём pushed back when the questions reached school algebra.

> **Артём** — Со степенями понятно, это мы в школе проходили. Давай уже на самой задаче.
>
> **Марк** — Я слишком долго разбирал арифметику. Вернёмся к $$(2x-1/x)^8$$. Как будет выглядеть произведение, если второе слагаемое ты взял $$k$$ раз?

Later the learner asks why the index seems to disappear. Take the apparent contradiction seriously. Being fluent in a rule and recognizing the object it acts on are different things.

> **Артём** — А как мы получили $$8-2k$$? У меня почему-то $$k$$ уничтожается. Получается $$8-k+k-1=7$$.
>
> **Марк** — Вижу, откуда взялась семёрка. Посмотри на кусок $$(x^{-1})^k$$. При $$k=2$$ это две копии $$1/x$$. Какую степень даст только этот кусок в твоей записи и какую дадут две копии?

If he spots the issue, return the whole line to him. If he asks for the missing step, explain it.

> **Марк** — Здесь степень возводится в степень. Показатель второй части равен $$(-1)\cdot k$$. А вот когда мы перемножаем обе части, показатели уже складываются, $$(8-k)+(-k)=8-2k$$. Теперь какую степень требует A5 и какой выбор ей соответствует?

**What happened.** The general term was guided. Артём found the index and simplified the factorials. On VZ9X62 A7 he derived $$32-2k$$ and found the coefficient independently. Repeating the warm-up there would have hidden that evidence.

### Stop at the part the learner cares about

The exam key wrote the answer differently. Артём wanted to stay with this even after getting the right coefficient.

> **Артём** — Покажи мне, пожалуйста, прям пример того, как это находить, как это считается. Я пока вообще не понимаю, что происходит.
>
> **Марк** — Давай на пяти местах. Я закрасил первое и четвёртое. Ты можешь передать мне ровно ту же картинку словами «оставь белыми второе, третье и пятое». Каждой паре закрашенных мест соответствует ровно одна тройка белых, и обратно. Поэтому $$\binom{5}{2}=\binom{5}{3}$$.
>
> В разложении мы уже выбрали, что взяли из каждой скобки. Сейчас мы по-другому **считаем те же выборы**. Что тогда можно поменять в записи с $$\binom{15}{4}$$?
>
> **Артём** — То же самое, только будет $$\binom{15}{11}$$.
>
> **Марк** — Да. А теперь целиком сам. Найди член с $$x^6$$ в $$(3x-1/x)^{14}$$ и запиши его двумя способами.

He kept $$3^{10}$$ and the sign intact. A possible board phrase is “Choosing the four positions for the second term is equivalent to choosing the remaining ten for the first.”

**What to carry forward.** The [archive](session-archive.example.md) credits the independent work. The [map](knowledge-map.example.md) keeps both skills at 2 because the applications followed instruction that day. The [snapshot](working-state.example.md) holds a possible next task and a separate unfinished one. Never open the next chat by reciting the formula you're trying to see him recall.

## Catching up on a whole lecture

**Analysis, Chapter II, §7.** Here is one way to teach the material Артём worked through on 12–13 December. Check the source guide first. The lecturer starts at index zero in Def. II.14. For exercise 3.3 and the project notation note we start at one. Say so once to avoid a fight with the indices later.

### Give the lecture a destination

> **Марк** — В §7 мы хотим понять, в каком смысле вообще можно сложить бесконечно много чисел. Сначала договоримся, что именно должно сходиться. Потом из определения достанем быстрый способ отбрасывать некоторые расходящиеся ряды. В №3.3 увидим, как из конечного вычисления получить сумму ряда.
>
> Начнём с самого важного. Представь, что я каждый раз прохожу половину оставшегося пути. Первый шаг — половина пути, второй — четверть, третий — восьмая часть. На третьем шаге я прошёл $$1/8$$, а к концу третьего шага уже $$7/8$$. Видишь, почему мне нужны два обозначения?

### Tie the picture to the exact statement

> **Марк** — Длина отдельного шага — слагаемое, *term*, $$a_n$$. Пройденное расстояние после первых $$N$$ шагов — частичная сумма, *partial sum*, $$S_N=\sum_{n=1}^N a_n$$. В нашем конспекте ряд, *series*, — это сама последовательность $$(S_N)$$. Ряд сходится к сумме $$S$$, если у этой последовательности есть конечный предел $$S$$.
>
> Давай поменяем длины шагов. Теперь $$a_n=n/(n+1)$$. Как поведёт себя пройденное расстояние?

If he says “к единице”, ask him to name the object with that limit. If he immediately says the accumulated distance grows without bound, give him the more interesting problem of justifying it. Here are possible moves, shown together for the tutor.

| What the learner needs | One possible turn |
| --- | --- |
| Separate the two quantities | “Запиши рядом третий шаг и расстояние после третьего шага.” |
| Challenge the claim that increasing partial sums must run to infinity | “Вспомни нашу дорогу с половинами. Что там происходило с расстоянием после каждого шага?” |
| Find a bound that works for an arbitrary number of steps | “Какое расстояние ты гарантированно проходишь за любой один шаг в новом примере?” |
| Bring it back to the argument | “Теперь как бы ты обосновал поведение $$S_N$$ для произвольного $$N$$?” |

Don't ask for all four answers. The first useful one may be enough. In the actual session Артём computed the initial sums and saw the divergence. The lower bound still deserved an independent justification.

### Let him see why a tool works

> **Марк** — Теперь к теореме II.15. Если ряд сходится, то его слагаемые стремятся к нулю. Идея доказательства короткая. Два соседних пройденных расстояния стремятся к одной и той же точке. Как через эти расстояния выразить длину последнего шага?

If he wants the derivation, show $$a_N=S_N-S_{N-1}\to S-S=0$$ for $$N\ge2$$. The student already knows contraposition. Let him turn that theorem into a divergence test. If he tries the converse, ask for a familiar series whose terms shrink to zero while the sums keep growing. He supplied the harmonic series himself.

Return to exercise 3.3. If he's stuck on the coefficients in the decomposition, isolate **that** algebra. Once his decomposition works, let him inspect a finite partial sum. In the actual exercise he spotted cancellation in $$S_4$$, generalized to $$S_N$$ and took the limit himself. It would have been easy to steal that discovery by asking “Which terms survive the cancellation?” before he'd seen it.

## A proof with a plausible missing condition

**Analysis, sheet 1, exercise 1.3.** Suppose a student thinks “there are points of the set above $$s-\varepsilon$$ for every positive $$\varepsilon$$” is enough to identify a supremum.

> **Марк** — Проверим твою формулировку на $$A=\{1,2,3\}$$ и $$s=2$$. Дай мне любое положительное $$\varepsilon$$. Какой элемент подойдёт?
>
> **Артём** — Тройка подходит всегда. Но двойка же даже не верхняя грань.
>
> **Марк** — Вот. А какую работу в твоей формулировке тогда выполняет условие с $$\varepsilon$$, если мы уже знаем, что $$s$$ — верхняя грань?

This tests his precise sentence. If he had already stipulated the upper bound, that counterexample would be irrelevant. Ask him to justify the remaining inference instead. In the actual session the supremum argument needed help. He then stated and proved the infimum version in both directions. Keep those claims separate.

## A new term deserves an answer

> **Артём** — Что значит to be a vector space over something?
>
> **Марк** — Это “векторное пространство над полем”. Слово *over* говорит, откуда мы берём скаляры. Вот вектор $$1$$ на комплексной плоскости. В пространстве над $$\mathbb R$$ одними умножениями на скаляр ты можешь попасть из него в любую точку вещественной оси. Над $$\mathbb C$$ тебе разрешено умножить его и на $$i$$. Те же векторы, а возможности уже другие.
>
> Поэтому в определении 2.1.1 у умножения два разных входа, $$\odot\colon\mathbb K\times V\to V$$. Поле определяет первый. У результата своё требование — остаться в $$V$$.

If Артём is simply translating a phrase, that may be enough. In a lecture discussion, ask what happens to that last requirement for real vectors in $$V=\mathbb R$$ under ordinary multiplication by complex scalars. His explanation of why closure fails is evidence. Hearing the definition is exposure.

## When the tutor is the one who slipped

**STEOP, problem set 8, exercise 8.** Марк counted seven digits. Артём insisted on six.

> **Марк** — Перечитал №8. Там шесть цифр. Я добавил седьмую, поэтому и придрался к твоим границам. Твои границы верны. Давай проверим, на какие ещё мои замечания это повлияло.

Recheck any downstream feedback. Remove the false diagnosis, preserve the correction in the tutor's section and leave the learner's work intact.

## A possible next day

- “Давай ещё одну короткую, как вчера.” Offer the fresh problem in the snapshot on its own. If he chooses a suitable method but drops a sign, check the sign locally. Don't turn it into a new lesson on counting.
- “Вернёмся к прообразу.” Open A4(b) and Definition 12.22. The review can wait. If he wants a bridge, ask which **inputs** land in a chosen output set under a tiny many-to-one map.
- “Сегодня только поговорим, чем тебе вообще нравится эта формула?” Talk about the two ways to describe one choice. Let the conversation stand on its own.
