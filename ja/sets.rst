.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

.. _sets:

集合
====

この教科書では今、転換点に差し掛かっている。これ以降はほとんどの場合、自然演繹法を使用しなくなり、通常の数学的証明に焦点を当てていくことにする。非形式的な数学が記号的な言葉でどのように表現されるか、また自然演繹法の規則が非形式的な文脈の中でどのように機能するかについては、引き続き考察していく。しかし、重点は証明の構造を図式化することではなく、通常の数学的論証をどのように記述するかに置かれる。Leanは依然として、非形式的な領域と形式的な領域をつなぐ橋渡しとしての役割を果たし続けるだろう。

この章では、数学的推論において極めて基本的な役割を果たす概念、すなわち「集合」という概念について考察する。

.. _elementary_set_theory:

初等集合論
----------

1895年に学術雑誌『Mathematische Annalen』に掲載された論文の中で、ドイツの数学者ゲオルク・カントールは、「集合」という概念について以下のように定義した。

    ここで「集合」とは、私たちの直感や思考によって一つの全体として捉えられる、特定された異なる対象들（これらを集合Mの「要素」と呼ぶ）の集合を指す。

それ以来、「集合」という概念は、さまざまな抽象的な概念や構造を統一するために用いられてきた。後ほど詳しく説明する公理論的集合論は、あらゆるものを集合として捉えることができる数学の基盤を提供しているのである。

広義に解釈すれば、\ *任意の*\ 集合を集合と見なすことができる。例えば、リンゴ・スター、数字7、そしてエンパイア・ステート・ビルディングのみを要素とする集合などが考えられる。しかし、このような広義の集合概念を用いる場合には注意が必要だ。ラッセルのパラドックスによれば、自身を要素としないすべての集合からなる集合\ :math:`S`\ を考えると、\ :math:`S`\ が自身の要素かどうかを問うときに矛盾が生じてしまうのだ。（実際に試してみてください！）集合論の公理群は、どのような集合が存在するかを規定しており、ラッセルのパラドックスのような矛盾を含む集合が生じないように、慎重に設計されているのである。

実際には、数学者たちは集合を使う際にそんなに自由奔放ではありません。通常は、自然数のような特定の領域を定め、その領域の部分集合を考えるのです。つまり、任意の「集合」ではなく、数の集合、点の集合、線の集合などを考えるのです。本書ではこの慣習に従い、集合と言うときは常に何らかの領域の要素からなる集合を指すものとします。

ある領域に属する\ :math:`A`\ 個の対象と、もう1つの対象\ :math:`x`\ が与えられているとき、\ :math:`x`\ が\ :math:`A`\ の要素であることを表すために\ :math:`x \in A`\ と書く。カントールの記述法によれば、ある領域がある性質\ :math:`P`\ を持つ場合、その性質を持つ要素들の集合を構成することができる。これは「集合構成記法」を用いて\ :math:`\{ x \mid P(x) \}`\ と表される。例えば、自然数の集合としては以下のようなものが考えられる。

-  :math:`\{n \mid \mbox{$n$ is even} \}`
-  :math:`\{n \mid \mbox{$n$ is prime} \}`
-  :math:`\{n \mid \mbox{$n$ is prime and greater than 2} \}`
-  :math:`\{n \mid \mbox{$n$ can be written as a sum of squares} \}`
-  :math:`\{n \mid \mbox{$n$ is equal to 1, 2, or 3}\}`

最後の例は\ :math:`\{1, 2, 3\}`\ というよりシンプルな表記で書かれています。文脈からドメインが明確でない場合は、\ :math:`\{n \in \mathbb{N} \mid \text{$n$ is even} \}`\ のように明示的に指定することもできます。

集合記法を用いることで、多くの一般的な集合や演算を定義することができます。\ *空集合*\ 、つまり\ :math:`\emptyset`\ とは、要素を1つも持たない集合のことです。

.. math::

   \emptyset = \{ x \mid \mbox{false} \}.

同様に、\ *全集合*\ として\ :math:`\mathcal U`\ を定義することもできる。これは、定義域に含まれるすべての要素で構成される集合である。

.. math::

   \mathcal U = \{ x \mid \mbox{true} \}.

2つの集合\ :math:`A`\ と\ :math:`B`\ が与えられたとき、それらの\ *和集合*\ とは、いずれかの集合に含まれるすべての要素からなる集合と定義される。

.. math::

   A \cup B = \{ x \mid \mbox{$x \in A$ or $x \in B$} \}.

そして、その「交差」とは、両者に共通する要素の集合であると定義する。

.. math::

   A \cap B = \{ x \mid \mbox{$x \in A$ and $x \in B$} \}.

:math:`A`\ からなる集合の\ *補集合*\ とは、\ :math:`A`\ に含まれない要素からなる集合と定義する。

.. math::

   \overline A = \{ x \mid \mbox{$x \notin A$} \}.

二つの集合\ :math:`A`\ と\ :math:`B`\ の\ *集合差*\ とは、\ :math:`A`\ に含まれているが\ :math:`B`\ には含まれていない要素の集合と定義する。

.. math::

   A \setminus B = \{ x \mid \mbox{$x \in A$ and $x \notin B$} \}.

二つの集合が等しいとは、それらが完全に同じ要素を持っている場合を指す。\ :math:`A`\ と\ :math:`B`\ が集合であるならば、\ :math:`A`\ のすべての要素が\ :math:`B`\ の要素である場合、\ :math:`A`\ は\ :math:`B`\ の\ *部分集合*\ であると言われ、これを\ :math:`A \subseteq B`\ と表記する。なお、\ :math:`A`\ が\ :math:`B`\ と等しいのは、\ :math:`A`\ が\ :math:`B`\ の部分集合であり、\ :math:`B`\ が\ :math:`A`\ の部分集合である場合に限られる。

また、これまで集合について述べてきたすべての内容は、記号論理で容易に表現することができる。基本集合や構成子の定義的性質を以下のように記述することができる。

- :math:`\forall x \; (x \in \emptyset \leftrightarrow \bot)`
- :math:`\forall x \; (x \in \mathcal U \leftrightarrow \top)`
- :math:`\forall x \; (x \in A \cup B \leftrightarrow x \in A \vee x \in B)`
- :math:`\forall x \; (x \in A \cap B \leftrightarrow x \in A \wedge x \in B)`
- :math:`\forall x \; (x \in \overline A \leftrightarrow x \notin A)`
- :math:`\forall x \; (x \in A \setminus B \leftrightarrow  x \in A \wedge x \notin B)`

:math:`A`\ が\ :math:`B`\ の部分集合であるという主張は\ :math:`\forall x \; (x \in A \to x \in B)`\ として表記でき、\ :math:`A`\ が\ :math:`B`\ と等しいという主張は\ :math:`\forall x \; (x \in A \leftrightarrow  x \in B)`\ として表記できる。これらはすべて\ *普遍的*\ な命題であり、つまり前置きに普遍量化子があり、その後に基本的な命題や命題論理の接続詞が続く形の命題である。これはつまり、集合に関する形式的な推論は、普遍量化子の規則と命題論理の規則だけを用いて行われることが多いということだ。

論理学者の中には、通常の数学的証明を、自然演繹法における「形式的証明」とは対照的な「非形式的証明」と呼ぶ人もいる。非形式的証明を書く際には、可読性が重視される。以下にその例を挙げる。

----

**定理。**\  \ :math:`A`\ , \ :math:`B`\ , \ :math:`C`\ をあるドメインの要素の集合とする。このとき、\ :math:`A \cap (B \cup C) = (A \cap B) \cup (A \cap C)`\ が成り立つ。

**証明。**\  \ :math:`x`\ を任意の値とする。そして、\ :math:`x`\ が\ :math:`A \cap (B \cup C)`\ に含まれていると仮定する。すると\ :math:`x`\ は\ :math:`A`\ に含まれ、\ :math:`x`\ が\ :math:`B`\ に含まれるか、\ :math:`x`\ が\ :math:`C`\ に含まれるかのどちらかである。前者の場合、\ :math:`x`\ は\ :math:`A`\ および\ :math:`B`\ に含まれ、したがって\ :math:`A \cap B`\ にも含まれる。後者の場合、\ :math:`x`\ は\ :math:`A`\ および\ :math:`C`\ に含まれ、したがって\ :math:`A \cap C`\ にも含まれる。いずれの場合も、\ :math:`x`\ は\ :math:`(A \cap B) \cup (A \cap C)`\ に含まれることになる。

逆に、\ :math:`x`\ が\ :math:`(A \cap B) \cup (A \cap C)`\ の中にあると仮定する。この場合、2つのケースが考えられる。

まず、\ :math:`x`\ が\ :math:`A \cap B`\ の中にあると仮定しましょう。すると\ :math:`x`\ は\ :math:`A`\ と\ :math:`B`\ の両方に存在します。\ :math:`x`\ が\ :math:`B`\ の中にあるため、\ :math:`B \cup C`\ にも存在し、それによって\ :math:`x`\ は\ :math:`A \cap (B \cup C)`\ の中に存在することになります。

2番目のケースも同様だ。仮に\ :math:`x`\ が\ :math:`A \cap C`\ の中にあるとする。すると\ :math:`x`\ は\ :math:`A`\ と\ :math:`C`\ の両方に存在し、したがって\ :math:`B \cup C`\ にも存在する。この場合も、要求通りに\ :math:`x`\ は\ :math:`A \cap (B \cup C)`\ の中に存在する。

----

この証明は記号論理学の証明とは見た目が大きく異なる。通常の証明では、記号よりも言葉を使うことが多い。もちろん数学では日常的に記号を使うが、「かつ」や「でない」といった言葉の代わりには使わない。数理論理学を扱う教科書を除くと、数学の教科書で記号\ :math:`\wedge`\ や\ :math:`\neg`\ を見かけることはほとんどない。

同様に、非形式的な証明の構造も、通常の段落や句読点を使って表現される。証明の構造を伝えるために、図解や改行、インデントに頼るべきではない。むしろ、道しるべや伏線といった文学的な手法を活用すべきだ。詳細に入る前に、証明の概要や主要な考え方を示すことはしばしば役立つ。また、段落の冒頭文は、説明的な文章と同様に、読者の予想を導くのに役立つ。

とはいえ、上記の証明の中に自然演繹の要素が暗に含まれているはずだ。形式的に言えば、この定理はある命題と等価である。

.. math::

   \forall x \; (x \in A \cap (B \cup C) \leftrightarrow  x \in (A \cap B) \cup (A \cap C)),

そして、証明もそれに従って進められる。「\ :math:`x`\ を任意のものとする」という表現は、\ :math:`\forall`\ の導入規則を意味しており、証明の残りの部分の構成は\ :math:`\leftrightarrow`\ の導入規則に基づいている。\ :math:`x`\ が\ :math:`A \cap (B \cup C)`\ に含まれているということは、暗に「かつ」という意味であり、論証では\ :math:`\wedge`\ の除去規則を用いて\ :math:`x \in A`\ および\ :math:`x \in B \cup C`\ を導き出している。\ :math:`x \in B \cup C`\ が含まれているということは、暗に「または」という意味であり、その後の証明は\ :math:`x \in B`\ か\ :math:`x \in C`\ のどちらかに応じてケース分けされて進められる。

「和」と「積」の定義が「と」と「または」に基づいて展開されることを考慮すると、前述の証明における「そのときにのみ」の方向性は、自然演繹法によって次のように表現することができる。

.. raw:: html

   <img src="_static/sets.1.png">

.. raw:: latex

   \begin{prooftree}
   \small
   \AXM{y \in A \cap (B \cup C)}
   \UIM{y \in B \cup C}

   \AXM{y \in A \cap (B \cup C)}
   \UIM{y \in A}
   \AXM{}
   \RLM{1}
   \UIM{y \in B}
   \BIM{y \in A \cap B}
   \UIM{y \in (A \cap B) \cup (A \cap C)}

   \AXM{y \in A \cap (B \cup C)}
   \UIM{y \in A}
   \AXM{}
   \RLM{1}
   \UIM{y \in C}
   \BIM{y \in A \cap C}
   \UIM{y \in (A \cap B) \cup (A \cap C)}
   \RLM{1}
   \TIM{y \in (A \cap B) \cup (A \cap C)}
   \end{prooftree}

次の章では、この論理的構造がLeanにおいてどのように具体化されているかを見ていく。しかし、自然演繹法を用いて長い証明を書くことは、数学的なアイデアを伝える上で最も効果的な方法とは言えない。したがって、ここでの目標は、自然演繹法の規則に基づいて考える方法を皆さんに教えることであり、その手順を日常的な英語で表現する方法を学んでもらうことである。

もう一つ例を挙げましょう。

----

**定理。**\  \ :math:`(A \setminus B) \setminus C = A \setminus (B \cup C)`\ .

**証明。**\  任意の\ :math:`x`\ を取り、\ :math:`x`\ が\ :math:`(A \setminus B) \setminus C`\ に含まれていると仮定する。すると\ :math:`x`\ は\ :math:`A \setminus B`\ に含まれるが\ :math:`C`\ には含まれないため、\ :math:`A`\ には含まれるが\ :math:`B`\ や\ :math:`C`\ には含まれない。これにより、\ :math:`x`\ は\ :math:`A`\ に含まれるが\ :math:`B \cup C`\ には含まれないため、\ :math:`A \setminus (B \cup C)`\ に含まれることになる。

逆に、\ :math:`x`\ が\ :math:`A \setminus (B \cup C)`\ に属すると仮定する。すると\ :math:`x`\ は\ :math:`A`\ に属し、\ :math:`B \cup C`\ に属さない。特に、\ :math:`x`\ は\ :math:`B`\ にも\ :math:`C`\ にも属さない。どちらかに属すれば\ :math:`B \cup C`\ に属するからである。よって\ :math:`x`\ は\ :math:`A \setminus B`\ に属し、さらに\ :math:`(A \setminus B) \setminus C`\ に属する。

----

非形式的な証明と形式的な証明の間で最も大きな違いは、詳細のレベルにあるかもしれない。非形式的な証明では、多くの場合、「自明だ」とか「明らかだ」と考えられるような詳細は省略され、新規で予期せぬ推論を明確に説明することにより多くの労力が費やされる。

良い証明を書くことは、良い論文を書くことと同じです。読者に結論が正しいことを納得してもらうためには、不必要な詳細で読者を圧倒することなく、論理を理解してもらう必要があります。具体的な読者像を念頭に置くと役立ちます。友人やルームメイト、家族にその論理を声に出して話してみてください。もし彼らが退屈そうにしているのであれば、匿名の読者がもっと理解してくれると期待するのは無理でしょう。

良い証明の書き方を学ぶための最良の方法の一つは、良い証明を読んでその書き方に注意を払うことです。特に分かりやすく、読み応えのある教科書を一冊選び、なぜそうなっているのかを考えてみましょう。

自然演繹や形式的検証は、証明が「正しい」ものであるための構成要素を理解するのに役立つが、証明が読みやすく、理解しやすいものであるための条件については、直感的な感覚を養う必要がある。

集合の演算
----------

計算は数学において中心的な役割を果たしており、数学的な証明においてもしばしば一連の計算が行われる。実際、ある計算そのものが、2つの式が同じ対象を表していることを証明するものと見なすこともできるのだ。

高校の代数では、生徒たちはよく次のような恒等式を証明するよう求められる。

----

**命題。**\  すべての自然数\ :math:`n`\ について、\ :math:`\frac{n(n+1)}{2} + (n + 1) = \frac{(n+1)(n+2)}{2}`\ が成り立つ。

----

一部の地域では、学生にこのような証明を書かせることがある。

----

**証明。**

.. math::

    \frac{n(n+1)}{2} + (n + 1) & =? \frac{(n+1)(n+2)}{2} \\
    \frac{n^2+n}{2} + \frac{2n + 2}{2} & =? \frac{n^2 + 3n + 2}{2} \\
    \frac{n^2+n + 2n + 2}{2} & =? \frac{n^2 + 3n + 2}{2} \\
    \frac{n^2+3n + 2}{2} & = \frac{n^2 + 3n + 2}{2}. \\

----

数学者たちは一般的にこれを見ると顔をしかめる。「絶対にやめなさい！」これは、複雑な等式から出発して最終的に\ :math:`x = x`\ を証明するという、いわゆる前進的推論の一例のように見える。もちろん、実際には各ステップが前のステップから必然的に導かれるということだ。これを「『それを示すだけで十分である』という表現を使えば、数学的な表現に近づけることができる。以下の説明の方が、数学的な用語により近いだろう。

----

**証明。**\  我々は以下を証明したい。

.. math::

   \frac{n(n+1)}{2} + (n + 1) = \frac{(n+1)(n+2)}{2}.

それを証明するには、それだけ示せば十分だ。

.. math::

    \frac{n^2+n}{2} + \frac{2n + 2}{2} = \frac{n^2 + 3n + 2}{2}.

そのためには、それを示せば十分だ。

.. math::

    \frac{n^2+n + 2n + 2}{2} = \frac{n^2 + 3n + 2}{2}.

しかし、この最後の方程式は明らかに正しい。

----

しかし、物語の流れはあまりスムーズではない。証明を逆順に進めることには良い理由がある場合もあるが、この例ではもっと順序良く証明を展開することも容易だ。以下に一例を挙げる。

----

**証明。**\  左辺を計算すると、以下のようになる。

.. math::

    \frac{n(n+1)}{2} + (n + 1) & = \frac{n^2+n}{2} + \frac{2n + 2}{2} \\
      & = \frac{n^2+n + 2n + 2}{2} \\
      & = \frac{n^2 + 3n + 2}{2}.

右側にも同様にあります。

.. math::

    \frac{(n+1)(n+2)}{2} = \frac{n^2 + 3n + 2}{2}.

つまり、要求通りに\ :math:`\frac{n(n+1)}{2} + (n + 1) = \frac{n^2 + 3n + 2}{2}`\ を1回だけ使用する必要があります。

----

このような場合、数学者たちはしばしば「左辺」を「LHS」、「右辺」を「RHS」という略語を使う。実際、ここでは証明を単一の順方向の計算として簡単に書き表すことができる。

----

**証明。**

.. math::

    \frac{n(n+1)}{2} + (n + 1) & = \frac{n^2+n}{2} + \frac{2n + 2}{2} \\
      & = \frac{n^2+n + 2n + 2}{2} \\
      & = \frac{n^2 + 3n + 2}{2} \\
      & = \frac{(n+1)(n+2)}{2}.

----

このような証明は明確で、簡潔で、読みやすいものだ。読者が直面する主な困難は、各ステップがなぜ正当であるのかを理解することだ。数学者の中には、このような計算に追加情報を付記したり、本文の前後に説明の言葉を加えたりすることもある。しかし理想的な状況とは、各ステップが十分に小さなものであり、それぞれが明確で説明を必要としないように計算を進めることだ。（もちろん、「明確」とは何かは、証明を読む人によって異なるだろう。）

二つの集合が同じ要素を持っている場合、それらは等しいと言われている。前のセクションでは、各集合の要素について論理的に考察することで、二つの集合が等しいことを証明したが、実際にはもっと効率的な方法もある。\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ がある領域\ :math:`\mathcal U`\ の部分集合であると仮定すると、以下の恒等式が成り立つ。

-  :math:`A \cup \overline A = \mathcal U`
-  :math:`A \cap \overline A = \emptyset`
-  :math:`\overline {\overline A} = A`
-  :math:`A \cup A = A`
-  :math:`A \cap A = A`
-  :math:`A \cup \emptyset = A`
-  :math:`A \cap \emptyset = \emptyset`
-  :math:`A \cup \mathcal U = \mathcal U`
-  :math:`A \cap \mathcal U = A`
-  :math:`A \cup B = B \cup A`
-  :math:`A \cap B = B \cap A`
-  :math:`(A \cup B) \cup C = A \cup (B \cup C)`
-  :math:`(A \cap B) \cap C = A \cap (B \cap C)`
-  :math:`\overline{A \cap B} = \overline A \cup \overline B`
-  :math:`\overline{A \cup B} = \overline A \cap \overline B`
-  :math:`A \cap (B \cup C) = (A \cap B) \cup (A \cap C)`
-  :math:`A \cup (B \cap C) = (A \cup B) \cap (A \cup C)`
-  :math:`A \cap (A \cup B) = A`
-  :math:`A \cup (A \cap B) = A`

これにより、計算を通じてさらなる等式を証明することができる。以下に一例を示す。

----

**定理**\ . あるドメイン\ :math:`\mathcal U`\ の部分集合である\ :math:`A`\ と\ :math:`B`\ を与えると、\ :math:`(A \cap \overline B) \cup B = A \cup B`\ が成り立つ。

**証明**\ 。

.. math::

   (A \cap \overline B) \cup B & = (A \cup B) \cap (\overline B \cup B)
   \\
   & = (A \cup B) \cap \mathcal U \\
   & = A \cup B.

----

もう一つ例を挙げましょう。

----

**定理**\ . あるドメイン\ :math:`\mathcal U`\ の部分集合である\ :math:`A`\ と\ :math:`B`\ を与えると、\ :math:`(A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B)`\ が成り立つ。

**証明**\ 。

.. math::

   (A \setminus B) \cup (B \setminus A) & = (A \cap \overline B) \cup (B \cap \overline A) \\
   & = ((A \cap \overline B) \cup B) \cap ((A \cap \overline B) \cup \overline A) \\
   & = ((A \cup B) \cap (\overline B \cup B)) \cap ((A \cup \overline A) \cap (\overline B \cup \overline A)) \\
   & = ((A \cup B) \cap \mathcal U) \cap (\mathcal U \cap \overline{B \cap A}) \\
   & = (A \cup B) \cap (\overline{A \cap B}) \\
   & = (A \cup B) \setminus (A \cap B).

----

従来から、論理的等価性の下では命題も集合も同様の恒等式を満たすことに気づいたことがあるだろう。これは偶然ではない。なぜなら、両者とも\ *ブール代数*\ の一例だからだ。以下に、上記の恒等式をブール代数の言葉で表現したものを示す。

-  :math:`A \vee \neg A = \top`
-  :math:`A \wedge \neg A = \bot`
-  :math:`\neg \neg A = A`
-  :math:`A \vee A = A`
-  :math:`A \wedge A = A`
-  :math:`A \vee \bot = A`
-  :math:`A \wedge \bot = \bot`
-  :math:`A \vee \top = \top`
-  :math:`A \wedge \top = A`
-  :math:`A \vee B = B \vee A`
-  :math:`A \wedge B = B \wedge A`
-  :math:`(A \vee B) \vee C = A \vee (B \vee C)`
-  :math:`(A \wedge B) \wedge C = A \wedge (B \wedge C)`
-  :math:`\neg(A \wedge B) = \neg A \vee \neg B`
-  :math:`\neg(A \vee B) = \neg A \wedge \neg B`
-  :math:`A \wedge (B \vee C) = (A \wedge B) \vee (A \wedge C)`
-  :math:`A \vee (B \wedge C) = (A \vee B) \wedge (A \vee C)`
-  :math:`A \wedge (A \vee B) = A`
-  :math:`A \vee (A \wedge B) = A`

ブール代数の言葉に置き換えると、上記の第一定理は次のようになる。

----

**定理。**\  ブール代数の要素である\ :math:`A`\ および\ :math:`B`\ を与える。このとき、\ :math:`(A \wedge \neg B) \vee B = B`\ が成り立つ。

**証明。**

.. math::

   (A \wedge \neg B) \vee B & = (A \vee B) \wedge (\neg B \vee B)
   \\
   & = (A \vee B) \wedge \top \\
   & = (A \vee B).

----

添字付き集合族
--------------

:math:`I`\ が集合である場合、時には\ :math:`I`\ の要素によってインデックス付けされた集合の\ *族*\ \ :math:`(A_i)_{i \in I}`\ を考えたいと思うことがある。例えば、ある順列に興味を持つかもしれない。

.. math::

   A_0, A_1, A_2, \ldots

自然数でインデックス付けされた集合についてである。この概念は、いくつかの例を挙げることで最もよく理解できる。

- 自然数\ :math:`n`\ については、\ :math:`n`\ 歳の現在生きている人々の集合として集合\ :math:`A_n`\ を定義することができます。各年齢に対応して、それぞれ集合が存在します。20歳の人は集合\ :math:`A_{20}`\ の要素であり、新生児は集合\ :math:`A_0`\ の要素です。集合\ :math:`A_{200}`\ は空です。この家族\ :math:`(A_n)_{n\in\mathbb{N}}`\ は、自然数をインデックスとする集合の集合です。

-  任意の実数\ :math:`r`\ について、\ :math:`B_r`\ を\ :math:`r`\ よりも大きな正の実数の集合として定義することができます。したがって、\ :math:`B_r = \{x\in \mathbb{R} \mid x > r \text{ and } x > 0\}`\ となります。このとき、\ :math:`(B_r)_{r\in\mathbb{R}}`\ は実数をインデックスとする集合の族となります。

-  すべての自然数\ :math:`n`\ について、\ :math:`C_n=\{k\in\mathbb{N} \mid k \text{ is a divisor of } n\}`\ を\ :math:`n`\ の約数の集合として定義することができる。

:math:`I`\ でインデックス付けされた集合の族\ :math:`(A_i)_{i\in I}`\ が与えられた場合、その\ *和集合*\ を構成することができる。

.. math::

   \bigcup_{i \in I} A_i = \{ x \mid x \in A_i \text{ for some $i \in I$} \}.

集合の族の\ *交差集合*\ を構成することもできる。

.. math::

   \bigcap_{i \in I} A_i = \{ x \mid x \in A_i \text{ for every $i \in I$} \}.

つまり、要素\ :math:`x`\ が\ :math:`\bigcup_{i \in I} A_i`\ に属するのは、\ :math:`I`\ に含まれる\ *ある*\ \ :math:`i`\ について\ :math:`x`\ が\ :math:`A_i`\ に属する場合に限られ、また\ :math:`x`\ が\ :math:`\bigcap_{i \in I} A_i`\ に属するのは、\ :math:`I`\ に含まれるすべての\ :math:`i`\ について\ :math:`x`\ が\ :math:`A_i`\ に属する場合に限られる。これらの関係は、記号論理において存在量詞および全称量詞によって表される。

-  :math:`\forall x \; (x \in \bigcup_{i \in I} A_i \leftrightarrow \exists i \in I \; (x \in A_i))`
-  :math:`\forall x \; (x \in \bigcap_{i \in I} A_i \leftrightarrow \forall i \in I \; (x \in A_i))`

上記の例に戻ると、各集合族の和集合および共通部分を計算することができる。最初の例では、\ :math:`\bigcup_{n \in \mathbb{N}} A_n`\ はすべての生存している人々の集合であり、\ :math:`\bigcap_{n \in \mathbb{N}} A_n = \emptyset`\ も同様である。また、\ :math:`\bigcup_{r \in \mathbb{R}} B_r = \mathbb{R}_{>0}`\ はすべての正の実数の集合であり、\ :math:`\bigcap_{r \in \mathbb{R}} B_r = \emptyset`\ も同様である。最後の例では、1はすべての自然数の約数であるため、\ :math:`\bigcup_{n \in \mathbb{N}} C_n = \mathbb{N}`\ と\ :math:`\bigcap_{n \in \mathbb{N}} C_n = \{1\}`\ が該当する。

:math:`I`\ にはたった2つの要素、例えば\ :math:`I=\{c, d\}`\ だけが含まれていると仮定しよう。\ :math:`(A_i)_{i\in I}`\ を、\ :math:`I`\ によってインデックス付けされた集合の族とする。\ :math:`I`\ には2つの要素があるため、この集合の族は\ :math:`A_c`\ と\ :math:`A_d`\ という2つの集合だけで構成されている。したがって、この集合の族の和集合および共通部分集合も、やはりこれら2つの集合の和集合および共通部分集合に他ならない。

.. math::

   \bigcup_{i \in I} A_i &= A_c \cup A_d\\
   \bigcap_{i \in I} A_i &= A_c \cap A_d.

つまり、2つの集合の和集合および共通部分は、集合族の和集合および共通部分の特別な場合に過ぎないのだ。

集合族の和集合や積集合についても同様の等式が成り立つ。そのいくつかを以下に示す。

-  :math:`A \cap \bigcup_{i \in I} B_i = \bigcup_{i \in I} (A \cap B_i)`
-  :math:`A \cup \bigcap_{i \in I} B_i = \bigcap_{i \in I} (A \cup B_i)`
-  :math:`\overline{\bigcap_{i \in I} A_i} = \bigcup_{i \in I} \overline{A_i}`
-  :math:`\overline{\bigcup_{i \in I} A_i} = \bigcap_{i \in I} \overline{A_i}`
-  :math:`\bigcup_{i \in I} \bigcup_{j \in J} A_{i,j} = \bigcup_{j \in J} \bigcup_{i \in I} A_{i,j}`
-  :math:`\bigcap_{i \in I} \bigcap_{j \in J} A_{i,j} = \bigcap_{j \in J} \bigcap_{i \in I} A_{i,j}`

最後の2行では、\ :math:`A_{i,j}`\ が2つの集合\ :math:`I`\ および\ :math:`J`\ によってインデックス付けされている。つまり、\ :math:`i \in I`\ および\ :math:`j\in J`\ ごとに集合\ :math:`A_{i,j}`\ が存在する。最初の4つの等式については、インデックス集合\ :math:`I`\ に2つの要素が含まれている場合、その規則が何を意味するのかを考えてみてください。

まず最初の恒等式を証明しましょう。主張\ :math:`x \in A \cap \bigcup_{i \in I} B_i`\ と\ :math:`x \in \bigcup_{i \in I} (A \cap B_i)`\ の論理的形式が、証明の構造を決定していることに注目してください。

----

**定理。**\  任意の領域\ :math:`U`\ の部分集合を\ :math:`A`\ とし、\ :math:`U`\ の部分集合の族を\ :math:`(B_i)_{i \in I}`\ とし、その各部分集合に\ :math:`I`\ によってインデックスが付けられているとする。このとき……

.. math::

   A \cap \bigcup_{i \in I} B_i = \bigcup_{i \in I} (A \cap B_i).

**証明。**\  仮に\ :math:`x`\ が\ :math:`A \cap \bigcup_{i \in I} B_i`\ の中にあるとする。すると、ある\ :math:`j \in I`\ に対して\ :math:`x`\ は\ :math:`A`\ の中にあり、\ :math:`x`\ は\ :math:`B_j`\ の中にある。したがって\ :math:`x`\ は\ :math:`A \cap B_j`\ の中にあり、ひいては\ :math:`\bigcup_{i \in I} (A \cap B_i)`\ の中にもある。

逆に、もし\ :math:`x`\ が\ :math:`\bigcup_{i \in I} (A \cap B_i)`\ の中にあるならば、\ :math:`I`\ の中のある\ :math:`j`\ に対して\ :math:`x`\ が\ :math:`A \cap B_j`\ の中にある。したがって\ :math:`x`\ は\ :math:`A`\ の中にあり、\ :math:`x`\ が\ :math:`B_j`\ の中にあるので\ :math:`\bigcup_{i \in I} B_i`\ の中にもある。結果として\ :math:`x`\ も\ :math:`A \cap \bigcup_{i \in I} B_i`\ の中にあることになり、これが要求されていた通りである。

----

.. _cartesian_product_and_power_set:

直積と冪集合
------------

二つの対象\ :math:`a`\ と\ :math:`b`\ からなる\ *順序対*\ は\ :math:`(a, b)`\ と表記される。\ :math:`a`\ をその順序対の\ *第一成分*\ 、\ :math:`b`\ を\ *第二成分*\ と呼ぶ。二つの順序対が等しいとは、第一成分が等しく、かつ第二成分も等しい場合に限る。記号で表すと、\ :math:`(a, b) = (c, d)`\ は\ :math:`a = c`\ であり、かつ\ :math:`b = d`\ であるときにのみ等しい。

二つの集合\ :math:`A`\ と\ :math:`B`\ が与えられたとき、これら二つの集合の\ *直積*\ \ :math:`A \times B`\ を、第一の要素が\ :math:`A`\ に属し、第二の要素が\ :math:`B`\ に属するすべての組からなる集合として定義する。集合記法で表すと、これは次のようになる。

.. math::

   A \times B = \{(a, b) \; \mid a \; \in A \text{ and } b \in B\}.

:math:`A`\ と\ :math:`B`\ がある領域\ :math:`\mathcal U`\ の部分集合であっても、\ :math:`A \times B`\ がその領域の部分集合になるとは限らない。ただし、\ :math:`\mathcal U \times \mathcal U`\ の部分集合にはなる。

一部の公理的基礎体系では、対という概念が原始的なものとして扱われている。公理的集合論においては、順序対を特定の集合として\ *定義*\ するのが一般的である。すなわち…

.. math::

   (a, b) = \{\{a\}, \{a, b\}\}.

:math:`a = b`\ の場合、この集合には要素が1つしか含まれません。

.. math::

   (a, a) = \{\{a\},\{a, a\}\} = \{\{a\},\{a\}\} = \{\{a\}\}.

この定理は、この定義が妥当であることを示している。

----

**定理。**\  上記の順序対の定義を用いると、\ :math:`(a, b) = (c, d)`\ は\ :math:`a = c`\ でありかつ\ :math:`b = d`\ である必要十分条件である。

**証明。**\  \ :math:`a = c`\ および\ :math:`b = d`\ が成り立つならば、明らかに\ :math:`(a, b) = (c, d)`\ も成り立つ。逆方向についても、\ :math:`(a, b) = (c, d)`\ が成り立つと仮定すると、それによって…

.. math::

   \underbrace{\{\{a\}, \{a, b\}\}}_L = \underbrace{\{\{c\}, \{c, d\}\}}_R.

まず\ :math:`a = b`\ と仮定しましょう。そうすると\ :math:`L = \{\{a\}\}`\ となります。これにより\ :math:`\{c\} = \{a\}`\ および\ :math:`\{c, d\} = \{a\}`\ が導かれ、さらに\ :math:`c = a`\ および\ :math:`d = a = b`\ も導かれることになります。

今、\ :math:`a \neq b`\ と仮定しよう。もし\ :math:`\{c\} = \{a, b\}`\ ならば、\ :math:`a`\ と\ :math:`b`\ はどちらも\ :math:`c`\ と等しいと結論づけられるが、これは\ :math:`a \neq b`\ と矛盾する。\ :math:`\{c\}\in L`\ であるため、\ :math:`\{c\}`\ は\ :math:`\{a\}`\ と等しくなければならず、それによって\ :math:`a = c`\ が成り立つ。\ :math:`\{a, b\} \in R`\ が分かっており、\ :math:`\{a, b\}\neq \{c\}`\ も分かっているので、\ :math:`\{a, b\} = \{c, d\}`\ と結論づけられる。これにより、\ :math:`b \in\{c, d\}`\ が成り立ち、\ :math:`b \neq a = c`\ からは\ :math:`b = d`\ と結論づけられる。

したがって、どちらの場合も\ :math:`a = c`\ および\ :math:`b = d`\ であると結論づけることができ、これにより定理が証明される。

----

順序対を用いることで、\ *順序三項組*\  \ :math:`(a, b, c)`\  を \ :math:`(a, (b, c))`\  として定義することができる。その後、\ :math:`(a, b, c) = (d, e, f)`\  が \ :math:`a = d`\  であり、かつ \ :math:`b = e`\  であり、かつ \ :math:`c = f`\  であることを証明することができる。これは演習問題で求められている内容だ。同様の方法で、\ :math:`n`\  個の要素からなる順序\ :math:`n`\ -元組も定義することができる。

集合\ :math:`A`\ が与えられたとき、その\ *部分集合全体の集合*\ \ :math:`\mathcal P(A)`\ を、\ :math:`A`\ のすべての部分集合の集合として定義することができる。集合構築子表記を用いると、これは次のように書くことができる。

.. math::

   \mathcal P(A) = \{B \mid B \subseteq A\}.

もし\ :math:`A`\ が\ :math:`\mathcal U`\ の部分集合であるならば、\ :math:`\mathcal P(A)`\ は\ :math:`\mathcal U`\ の部分集合であるとは限らないが、常に\ :math:`\mathcal P(\mathcal U)`\ の部分集合である。

演習問題
--------

#. 次の定理を証明せよ。\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ を、ある領域の要素からなる集合とする。このとき\ :math:`A \cup (B \cap C) = (A \cup B) \cap (A \cup C)`\ が成り立つ。（以降、自然演繹や Lean の指定がない限り、「証明せよ」や「示せ」は、記号論理ではなく通常の数学の言葉を用いて証明することを求める。）

#. 以下の定理を証明せよ。\ :math:`A`\ および\ :math:`B`\ をあるドメインの要素の集合とする。このとき、\ :math:`\overline{A \setminus B} = \overline{A} \cup B`\ が成り立つ。

#. 2つの集合\ :math:`A`\ と\ :math:`B`\ が共通する要素を持たない場合、それらは\ *互いに排他的*\ であると言われる。\ :math:`A`\ と\ :math:`B`\ が互いに排他的である場合、\ :math:`C \subseteq A`\ と\ :math:`D \subseteq B`\ も互いに排他的であることを示せ。さらに、それによって\ :math:`C`\ と\ :math:`D`\ も互いに排他的であることを証明せよ。

#. :math:`A`\ と\ :math:`B`\ を集合とする。両者が同じ要素を持つことを示すことで、\ :math:`(A \setminus B) \cup (B \setminus A) = (A \cup B) \setminus (A \cap B)`\ が成り立つことを証明しなさい。

#. :math:`A`\ , \ :math:`B`\ , \ :math:`C`\ をある集合\ :math:`\mathcal U`\ の部分集合とする。上記の恒等式を用いて、恒等式\ :math:`A \setminus (B \cup C) = (A \setminus B) \setminus C`\ を計算的に証明しなさい。また、一般的に\ :math:`C \setminus D = C \cap \overline D`\ が成り立つという事実も利用しなさい。

#. 同様に、\ :math:`(A \setminus B) \cup (A \cap B) = A`\ についても計算的な証明を示しなさい。

#. 以下の各命題について、計算的な証明を示しなさい。

   -  :math:`A \setminus B = A \setminus (A \cap B)`
   -  :math:`A \setminus B = (A \cup B) \setminus B`
   -  :math:`(A \cap B) \setminus C = (A \setminus C) \cap B`

#. :math:`(A_{i,j})_{i \in I, j \in J}`\ が2つの集合\ :math:`I`\ および\ :math:`J`\ によってインデックス付けされたファミリーであるならば、以下のことを証明せよ。

   .. math::

        \bigcup_{i \in I}\bigcap_{j \in J} A_{i, j} \subseteq \bigcap_{j \in J}\bigcup_{i \in I} A_{i, j}.

   また、逆包含関係が成り立たない\ :math:`(A_{i,j})_{i \in I, j \in J}`\ の例を見つけなさい。

#. 計算的推論を用いて証明せよ。

   .. math::

        \left(\bigcup_{i \in I}A_i\right)\cap \left(\bigcup_{j \in J}B_j\right) = \bigcup_{\substack{i \in I \\ j \in J}}(A_i \cap B_j).

   記号\ :math:`\bigcup_{\substack{i \in I \\ j \in J}}(A_i \cap B_j)`\ は\ :math:`\bigcup_{i \in I} \bigcup_{j \in J}(A_i \cap B_j)`\ を意味します。

#. 定義\ :math:`(a, b, c) = (a, (b, c))`\ を用いて、\ :math:`(a, b, c) = (d, e, f)`\ が\ :math:`a = d`\ 、\ :math:`b = e`\ 、\ :math:`c = f`\ のいずれとも必要十分条件であることを示しなさい。

#. :math:`A \times (B \cup C) = (A \times B) \cup (A \times C)`\ であることを証明せよ。

#. :math:`(A \cap B) \times (C \cap D) = (A \times C) \cap (B \times D)`\ を証明せよ。\ :math:`(A \cup B) \times (C \cup D)`\ をデカルト積の和で表す式を求め、その式が正しいことを証明せよ。

#. :math:`A \subseteq B`\ は\ :math:`\mathcal P(A) \subseteq \mathcal P(B)`\ と必要十分条件であることを証明せよ。
