.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

一階述語論理の自然演繹
======================

推論規則
--------

前章では、一階述語論理の言語構造およびその使用を規制する規則について説明した。ここでそれらをまとめる。

.. include:: inference_rules_for_first_order_logic.rst

全称量化子
----------

以下に示す自然演繹による証明の例は、すべての\ :math:`x`\ について\ :math:`A(x)`\ が成り立ち、すべての\ :math:`x`\ について\ :math:`B(x)`\ が成り立つならば、すべての\ :math:`x`\ についてもそれらが共に成り立つことを示している。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.4.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\fa x A(x)}
   \UIM{A(y)}
   \AXM{}
   \RLM{2}
   \UIM{\fa x B(x)}
   \UIM{B(y)}
   \BIM{A(y) \wedge B(y)}
   \UIM{\fa y (A(y) \wedge B(y))}
   \RLM{2}
   \UIM{\fa x B(x) \to \fa y (A(y) \wedge B(y))}
   \RLM{1}
   \UIM{\fa x A(x) \to (\fa x B(x) \to \fa y (A(y) \wedge B(y)))}
   \end{prooftree}

仮定1でも仮定2でも\ :math:`y`\ については言及されていないため、普遍量化子が導入される段階では\ :math:`y`\ は実際には「任意のもの」であると言える。

もう一つ例を挙げましょう。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.5.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\fa x A(x)}
   \UIM{A(y)}
   \UIM{A(y) \vee B(y)}
   \UIM{\fa x (A(x) \vee B(x))}
   \RLM{1}
   \UIM{\fa x A(x) \to \fa x (A(x) \vee B(x))}
   \end{prooftree}

練習問題として、以下のことを証明してみてください。

.. math::

   \forall x \; (A(x) \to B(x)) \to (\forall x \; A(x) \to \forall x \; B(x)).

さて、もっと難しい問題を考えてみましょう。ある町に、自分で髭を剃らない男性だけを剃る理髪師がいるとします。この主張が矛盾であることを、以下のように非形式的に論じて証明してください。

    仮定によれば、その理髪師が自分の髭を剃るかどうかは、自分の髭を剃らないかどうかと必要十分条件で関連している。この命題を(*)と呼ぶ。

    もし理髪師が自分自身の髭を剃るとしたら、(*)によればそれは彼が自分の髭を剃らないことを意味する。これは矛盾である。したがって、理髪師は自分自身の髭を剃らないのだ。

    しかし、再び(*)を使うと、これは理髪師が自分自身の髭を剃るということを意味する。しかし、これは先ほど示した「理髪師は自分自身の髭を剃らない」という事実に矛盾する。

これを自然演繹法による形式的な論証に変換してみてください。

自然数の例に戻って、演繹的な概念がどのように機能するかを見てみましょう。例えば、\ :math:`\mathit{even}`\ と\ :math:`\mathit{odd}`\ を次のように定義したとします。そうすることで、以下のようなことを証明することができるとします：

-  :math:`\forall n \; (\neg \mathit{even}(n) \to \mathit{odd}(n))`
-  :math:`\forall n \; (\mathit{odd}(n) \to \neg \mathit{even}(n))`

それでは、\ :math:`\forall n \; (\mathit{even}(n) \vee \mathit{odd}(n))`\ を以下のように導き出すことができる：

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.6.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \UIM{\mathit{even}(n) \vee \neg \mathit{even}(n)}
   \AXM{}
   \RLM{1}
   \UIM{\mathit{even}(n)}
   \UIM{\mathit{even}(n) \vee \mathit{odd}(n)}
   \AXM{}
   \UIM{\fa n (\neg \mathit{even}(n) \to \mathit{odd}(n))}
   \UIM{\neg \mathit{even} (n) \to \mathit{odd}(n)}
   \AXM{}
   \RLM{1}
   \UIM{\neg \mathit{even}(n)}
   \BIM{\mathit{odd}(n)}
   \UIM{\mathit{even}(n) \vee \mathit{odd}(n)}
   \RLM{1}
   \TIM{\mathit{even}(n) \vee \mathit{odd}(n)}
   \UIM{\fa n (\mathit{even} (n) \vee \mathit{odd}(n))}
   \end{prooftree}

また、\ :math:`\forall n \; \neg (\mathit{even}(n) \wedge \mathit{odd}(n))`\ も証明することができる：

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.7.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \UIM{\mathit{odd}(n) \to \neg \mathit{even}(n)}
   \AXM{}
   \RLM{H}
   \UIM{\mathit{even}(n) \wedge \mathit{odd}(n)}
   \UIM{\mathit{odd}(n)}
   \BIM{\neg \mathit{even}(n)}
   \AXM{}
   \RLM{H}
   \UIM{\mathit{even}(n) \wedge \mathit{odd}(n)}
   \UIM{\mathit{even}(n)}
   \BIM{\bot}
   \RLM{H}
   \UIM{\neg (\mathit{even}(n) \wedge \mathit{odd}(n))}
   \UIM{\fa n \neg (\mathit{even}(n) \wedge \mathit{odd}(n))}
   \end{prooftree}

基本的な推論規則のモデル化から、実際の数学的証明のモデル化へと移行するにつれて、Leanにおいては焦点が自然演繹から形式証明へと移っていく傾向にある。自然演繹にもその有用性はある。論理的推論のモデルとして、健全性や完全性といったメタ理論的性質を研究する上で便利な手段を提供してくれるからだ。しかし、システム内で実際に作業を行う場合には、Leanのような証明言語の方がより効率的に処理が可能であり、より読みやすい証明を生成することができる。

存在量化子
----------

存在量化子に関する除去規則の背後にある直感としては、もし\ :math:`\exists x \; A(x)`\ が分かっていれば、\ :math:`y`\ に依存しない結論を証明するために、\ :math:`A(y)`\ を満たす任意の要素\ :math:`y`\ について一時的に推論を行うことができる、というものです。以下にその使用例を示します。次の証明では、\ :math:`A`\ と\ :math:`B`\ の両方を満たす何かが存在することが分かっていれば、特に\ :math:`A`\ を満たす何かが存在することも分かる、とされています。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.8.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\exists  x (A(x) \wedge B(x))}
   \AXM{}
   \RLM{2}
   \UIM{A(y) \wedge B(y)}
   \UIM{A(y)}
   \UIM{\exists  x A(x)}
   \RLM{2}
   \BIM{\exists  x A(x)}
   \RLM{1}
   \UIM{\exists  x (A(x) \wedge B(x)) \to \exists  x A(x)}
   \end{prooftree}

以下の証明は、\ :math:`A`\ または\ :math:`B`\ のいずれかを満たすものが存在するならば、\ :math:`A`\ を満たすものが存在するか、\ :math:`B`\ を満たすものが存在することを示している。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.9.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\ex x (A(x) \vee B(x))}
   \AXM{}
   \RLM{2}
   \UIM{A(y) \vee B(y)}
   \AXM{}
   \RLM{3}
   \UIM{A(y)}
   \UIM{\ex x A(x)}
   \UIM{\ex x A(x) \vee \ex x B(x)}
   \AXM{}
   \RLM{3}
   \UIM{B(y)}
   \UIM{\ex x B(x)}
   \UIM{\ex x A(x) \vee \ex x B(x)}
   \RLM{3}
   \TIM{\ex x A(x) \vee \ex x B(x)}
   \RLM{2}
   \BIM{\ex x A(x) \vee \ex x B(x)}
   \RLM{1}
   \UIM{\ex x (A(x) \vee B(x)) \to \ex x A(x) \vee \ex x B(x))}
   \end{prooftree}

この例はもっと複雑な構造をしています。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.10.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{2}
   \UIM{\ex x (A(x) \wedge B(x))}
   \AXM{}
   \RLM{1}
   \UIM{\fa x (A(x) \to \neg B(x))}
   \UIM{A(x) \to \neg B(x)}
   \AXM{}
   \RLM{3}
   \UIM{A(x) \wedge B(x)}
   \UIM{A(x)}
   \BIM{\neg B(x)}
   \AXM{}
   \RLM{3}
   \UIM{A(x) \wedge B(x)}
   \UIM{B(x)}
   \BIM{\bot}
   \RLM{3}
   \BIM{\bot}
   \RLM{2}
   \UIM{\neg\ex x(A(x) \wedge B(x))}
   \RLM{1}
   \UIM{\fa x (A(x) \to \neg B(x)) \to \neg\ex x(A(x) \wedge B(x))}
   \end{prooftree}

この証明において、存在消去規則（\ :math:`3`\ とラベル付けされた行）が用いられており、2つの仮説が同時に取り消されている。なお、この規則が適用される際には、仮説\ :math:`\forall x \; (A(x) \to \neg B(x))`\ はまだ取り消されていない。したがって、この式が変数\ :math:`x`\ を自由に含んでいないことを確認する必要がある。しかし、これは問題ない。なぜなら、この仮説において\ :math:`x`\ は束縛変数としてのみ含まれているからだ。

別の例として、\ :math:`P`\ の中に\ :math:`x`\ が現れない場合、\ :math:`\exists x \; P`\ は\ :math:`P`\ と同等である。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.11.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\ex x P}
   \AXM{}
   \RLM{2}
   \UIM{P}
   \RLM{2}
   \BIM{P}
   \AXM{}
   \RLM{1}
   \UIM{P}
   \UIM{\ex x P}
   \RLM{1}
   \BIM{\ex x P \leftrightarrow P}
   \end{prooftree}

これは短いながらも難しい例なので、注意深く見ていきましょう。左側では、\ :math:`\exists x \; P`\ を仮定することで\ :math:`P`\ を導き出します。\ :math:`P`\ を仮定すると、存在消去法によってこの仮定を直ちに取り消すことができます。なぜなら\ :math:`x`\ は\ :math:`P`\ には現れないので、どの仮定や結論の中にも自由に存在するわけではないからです。右側では、存在導入法を用いて\ :math:`P`\ から\ :math:`\exists x \; P`\ を導き出します。

.. _equality:

等号
----

等式に関する自然演繹の規則を思い出してください：

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.12.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \UIM{t = t}
   \DP
   \quad
   \AXM{s = t}
   \UIM{t = s}
   \DP
   \quad
   \AXM{r = s}
   \AXM{s = t}
   \BIM{r = t}
   \DP
   \\
   \ \\
   \AXM{s = t}
   \UIM{r(s) = r(t)}
   \DP
   \quad
   \AXM{s = t}
   \AXM{P(s)}
   \BIM{P(t)}
   \DP
   \end{center}

ここで、ある一階言語が暗黙的に定められており、\ :math:`r`\ 、\ :math:`s`\ 、\ :math:`t`\ はその言語における任意の項であることに注意してください。また、項に関して関数記法を使用するという慣習を採用していることも覚えておいてください。例えば、\ :math:`r(x)`\ を算術の言語における項\ :math:`(x + y) \times (z + 0)`\ と考えるならば、\ :math:`r(0)`\ は項\ :math:`(0 + y) \times (z + 0)`\ であり、\ :math:`r(u + v)`\ は項\ :math:`((u + v) + y) \times (z + 0)`\ となります。したがって、2行目に記載されている最初の推論の一例は次のようなものです：

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.13.png">

.. raw:: latex

   \begin{center}
   \AXM{u + v = 0}
   \UIM{((u + v) + y) \times (z + 0) = (0 + y) \times (z + 0)}
   \DP
   \end{center}

その行にある2番目の公理も同様であるが、今度は\ :math:`P(x)`\ が任意の\ *公式*\ を表している。以下の推論がその例である。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.13a.png">

.. raw:: latex

   \begin{center}
   \AXM{u + v = 0}
   \AXM{x + (u + v) < y}
   \BIM{x + 0 < y}
   \DP
   \end{center}

注意すべきは、反射性の公理である\ :math:`t = t`\ が、前提を持たない規則として記述されている点です。証明でこれを使用しても、仮説としては扱われません。それは論理体系自体に組み込まれているのです。

実際、2行目にある最初の推論は、2行目の推論の特別なケースと考えることができる。例えば、式\ :math:`((u + v) + y) \times (z + 0) = (x + y) \times (z + 0)`\ を考えてみよう。\ :math:`x`\ の代わりに\ :math:`u + v`\ を代入すると、自己反復性の例が得られる。一方、\ :math:`0`\ を代入すると、上述の最初の例の結論が得られる。したがって、以下の推論は、自己反復性と上述の2番目の置換規則のみを用いて最初の推論を導き出したものである。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.14.png">

.. raw:: latex

   \begin{center}
   \AXM{u + v = 0}
   \AXM{}
   \UIM{((u + v) + y) \times (z + 0) = ((u + v) + y) \times (z + 0)}
   \BIM{((u + v) + y) \times (z + 0) = (0 + y) \times (z + 0)}
   \DP
   \end{center}

大まかに言えば、望む結論を得るために、自己反復の例における\ :math:`u + v`\ の2番目の出現箇所を\ :math:`0`\ に置き換えているのだ。

等式の規則により、記号論理において計算を行うことができる。これは通常、これまでに議論した等式の規則と、いくつかの一般的な恒等式を組み合わせて使用することを意味する。例えば、任意の実数\ :math:`x`\ 、\ :math:`y`\ 、\ :math:`z`\ について、以下のような恒等式が成り立つ：

-  加法の交換律：\ :math:`x + y = y + x`
-  加算の結合律：\ :math:`(x + y) + z = x + (y + z)`
-  加法的単位元：\ :math:`x + 0 = 0 + x = x`
-  加法的逆元：\ :math:`-x + x = x + -x = 0`
-  乗法の単位元：\ :math:`x \cdot 1 = 1 \cdot x = x`
-  乗法の交換律：\ :math:`x \cdot y = y \cdot x`
-  乗法の結合律：\ :math:`(x \cdot y) \cdot z = x \cdot (y \cdot z)`
-  分配律：\ :math:`x \cdot (y + z) = x \cdot y + x \cdot z, \quad (x + y) \cdot z = x \cdot z + y \cdot z`

各命題の前には暗黙の普遍量化子が存在し、それによってその命題が\ :math:`x`\ 、\ :math:`y`\ 、\ :math:`z`\ のいかなる値に対しても成り立つとされている。特に、\ :math:`x`\ 、\ :math:`y`\ 、\ :math:`z`\ も整数や有理数である可能性があることに注意してほしい。実数、有理数、または整数を用いた計算では、一般的にこのような性質が関与している。

この戦略とは、普遍量化子に対する除去規則を用いて一般的な恒等式を具体化し、必要に応じて対称性を利用して方程式の方向性を適切に調整し、その後等式に対する置換規則を使って以前に得られた結果の中の何らかの項を変更するというものである。例えば、以下に示すのは、加算の交換律と結合律のみを用いて行われた、単純な恒等式\ :math:`\forall x, y, z \; ((x + y) + z = (x + z) + y)`\ に対する自然演繹による証明である。関連する恒等式を表すために簡潔な名称を使用し、普遍量化子の導入規則および除去規則を複数回適用した結果を1つのステップとしてまとめている。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.15.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \UIM{\mathsf{assoc}\strut}
   \UIM{(x + y) + z = x + (y + z)}

   \AXM{}
   \UIM{\mathsf{comm}\strut}
   \UIM{y + z = z + y}
   \UIM{x + (y + z) = x + (z + y)}

   \AXM{}
   \UIM{\mathsf{assoc}\strut}
   \UIM{(x + z) + y = x + (z + y)}
   \UIM{x + (z + y) = (x + z) + y}

   \BIM{x + (y + z) = (x + z) + y}

   \BIM{(x + y) + z = (x + z) + y}
   \UIM{\fa {x, y, z} ((x + y) + z = (x + z) + y)}
   \DP
   \end{center}

自然演繹を用いてこのような計算を行っても、特に興味深いことを学べるわけではありませんが、1、2つ例を試して慣れてみるとよいでしょう。そして、そういう計算が可能であるという事実を知ることに喜びを感じることができるはずです。

反例と相対化された量化子
------------------------

次のような主張を考えてみよう。

    すべての素数は奇数である。

一階述語論理においては、これを\ :math:`\forall p \; (\mathit{prime}(p) \to \mathit{odd}(p))`\ のように表現することができる。しかし、この命題は偽である。なぜなら、2という偶数の素数が存在するからだ。このような例を、その命題に対する「反例」と呼ぶ。

より一般的に言えば、ある公式\ :math:`\forall x \; A(x)`\ が与えられたとき、反例とは、\ :math:`\neg A(t)`\ が成り立つような値\ :math:`t`\ のことである。このような反例は、元の公式が偽であることを示している。なぜなら、以下のような等価性が成り立つからだ：\ :math:`\neg \forall x \; A(x) \leftrightarrow \exists x \; \neg A(x)`\ 。したがって、\ :math:`\neg A(t)`\ が成り立つような値\ :math:`t`\ を見つけた場合、存在導入規則によって\ :math:`\exists x \; \neg A(x)`\ が成り立つと結論づけることができ、さらに上述の等価性によって\ :math:`\neg \forall x \; A(x)`\ も成り立つ。以下にその等価性の証明を示す。

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.16.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\neg\fa x A(x)}
   \AXM{}
   \RLM{4}
   \UIM{\neg(\ex x \neg A(x))}
   \AXM{}
   \RLM{5}
   \UIM{\neg A(x)}
   \UIM{\ex x \neg A(x)}
   \BIM{\bot}
   \RLM{5}
   \UIM{A(x)}
   \UIM{\fa x A(x)}
   \BIM{\bot}
   \RLM{4}
   \UIM{\ex x \neg A(x)}
   \AXM{}
   \RLM{1}
   \UIM{\ex x \neg A(x)}
   \AXM{}
   \RLM{3}
   \UIM{\neg A(y)}
   \AXM{}
   \RLM{2}
   \UIM{\fa x A(x)}
   \UIM{A(y)}
   \BIM{\bot}
   \RLM{3}
   \BIM{\bot}
   \RLM{2}
   \UIM{\neg\fa x A(x)}
   \RLM{1}
   \BIM{\neg\fa x A(x) \leftrightarrow \ex x \neg A(x)}
   \end{prooftree}

この証明について一つ注記すると、\ :math:`4`\ で示されたステップでは存在導入規則を使用することはできない。なぜなら、その時点で私たちが持っているのは\ :math:`\neg \forall x \; A(x)`\ という仮定のみであり、その仮定からは特定の項\ :math:`t`\ について\ :math:`\neg A(t)`\ を証明することができないからだ。したがって、そこでは背理法を用いて証明を行うのである。

演習として、自身で「対偶」な等価性を証明してみてください：\ :math:`\neg \exists x \; A(x) \leftrightarrow \forall x \; \neg A(x)`\ 。これは背理法を使わなくても証明できます。

:numref:`第%s章 <first_order_logic>`\ では、普遍量化子の範囲を限定するために相対化をどのように使用するかの例を見た。例えば、「すべての素数は1より大きい」と言いたいとする。一階論理では、これは\ :math:`\forall n (\mathit{prime}(n) \to n > 1)`\ のように表現できる。なぜなら、元の命題は「すべての自然数について、それが素数であれば1より大きい」という命題と等価だからである。同様に、「100より大きな素数が存在する」と言いたいとすると、これは「100より大きくて素数である自然数が存在する」という命題に等価であり、\ :math:`\exists n \; (\mathit{prime}(n) \wedge n > 100)`\ のように表現できる。

練習問題として、量化子の否定に関する上記の結果を、相対化された量化子についても証明してみてください。具体的には、以下の命題を証明してください。

-  :math:`\neg \exists x \; (A(x) \wedge B(x)) \leftrightarrow \forall x \; ( A(x) \to \neg B(x))`
-  :math:`\neg \forall x \; (A(x) \to B(x)) \leftrightarrow \exists x (A(x) \wedge \neg B(x))`

参考までに、量化子を含む有効な文の一覧を以下に示します：

-  :math:`A`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\forall x \; A \leftrightarrow A`\ とする。
-  :math:`A`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\exists x \; A \leftrightarrow A`\ とする。
-  :math:`\forall x \; (A(x) \land B(x)) \leftrightarrow \forall x \; A(x) \land \forall x \; B(x)`
-  :math:`B`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\exists x \; (A(x) \land B) \leftrightarrow \exists \; x A(x) \land B`\ とする。
-  :math:`\exists x \; (A(x) \lor B(x)) \leftrightarrow \exists \; x A(x) \lor \exists \; x B(x)`
-  :math:`B`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\forall x \; (A(x) \lor B) \leftrightarrow \forall x \; A(x) \lor B`\ を使用する。
-  :math:`B`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\forall x \; (A(x) \to B) \leftrightarrow (\exists x \; A(x) \to B)`\ とする。
-  :math:`B`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\exists x \; (A(x) \to B) \leftrightarrow (\forall x \; A(x) \to B)`\ とする。
-  :math:`A`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\forall x \; (A \to B(x)) \leftrightarrow (A \to \forall x \; B(x))`\ とする。
-  :math:`B`\ で\ :math:`x`\ が空いていない場合は、\ :math:`\exists x \; (A(x) \to B) \leftrightarrow (A(x) \to \exists \; x B)`\ を使用する。
-  :math:`\exists x \; A(x) \leftrightarrow \neg \forall x \; \neg A(x)`
-  :math:`\forall x \; A(x) \leftrightarrow \neg \exists x \; \neg A(x)`
-  :math:`\neg \exists x \; A(x) \leftrightarrow \forall x \; \neg A(x)`
-  :math:`\neg \forall x \; A(x) \leftrightarrow \exists x \; \neg A(x)`

これらすべては自然演繹によって導き出すことができる。最後の2つの規則により、否定を内側に移動させることができるため、一階述語式を否定標準形に変換し続けることが可能になる。その他の規則により、量化子を任意の述語式の前に移動させることもできるが、一般的にはその方法は複数存在する。例えば、次のような述語式の場合などである。

.. math::

   \forall x \; A(x) \to \exists y \; \forall z \; B(y, z)

どちらも等しいことになる。

.. math::

   \exists x, y \; \forall z \; (A(x) \to B(y, z))

そして

.. math::

   \exists y \; \forall z \; \exists x \; (A(x) \to B(y, z)).

すべての量化子が式の前に置かれている場合、その式は「prenex形」と呼ばれる。

演習問題
--------

#. 自然演繹による証明を示しなさい。

   .. math::
        \forall x \; (A(x) \to B(x)) \to (\forall x \; A(x) \to \forall x \; B(x)).

#. 仮定\ :math:`\forall x \; (A(x) \vee B(x))`\ および\ :math:`\forall y \; \neg A(y)`\ から、\ :math:`\forall x \; B(x)`\ を自然演繹によって証明せよ。

#. 仮説\ :math:`\forall x \; (\mathit{even}(x) \vee \mathit{odd}(x))`\ および\ :math:`\forall x \; (\mathit{odd}(x) \to \mathit{even}(s(x)))`\ から、自然演繹による証明\ :math:`\forall x \; (\mathit{even}(x) \vee \mathit{even}(s(x)))`\ を導き出しなさい。（\ :math:`s(x)`\ を\ :math:`s(x) = x + 1`\ によって定義される関数と考えると理解しやすいかもしれません。）

#. :math:`\exists x \; A(x) \vee \exists x \; B(x) \to \exists x \; (A(x) \vee B(x))`\ の自然演繹による証明を示しなさい。

#. 前提\ :math:`\exists x \; (A(x) \wedge B(x))`\ および\ :math:`\forall x \; (A(x) \wedge B(x) \to C(x))`\ から、\ :math:`\exists x \; (A(x) \wedge C(x))`\ を自然演繹によって証明せよ。

#. 前節で述べられた他の等価性のいくつかを証明しなさい。

#. 「誰も政治家を信じていない」という命題を一階述語論理で表現するさまざまな方法について考えてみよう。

   -  :math:`\forall x \; (\mathit{politician}(x) \to \forall y \; (\neg \mathit{trusts}(y,x)))`
   -  :math:`\forall x,y \; (\mathit{politician}(x) \to \neg \mathit{trusts}(y,x))`
   -  :math:`\neg \exists x,y \; (\mathit{politician}(x) \wedge \mathit{trusts}(y,x))`
   -  :math:`\forall x, y \; (\mathit{trusts}(y,x) \to \neg \mathit{politician}(x))`

   これらはすべて論理的に等価である。2番目と4番目の命題については、一方からもう一方へと自然演繹による証明を示すことで、その等価性を証明せよ。（手短にするために、\ :math:`\forall`\ に記載されている導入規則や除去規則を用いれば、一度の操作で両方の変数を導入/除去することができる。）

#. 以下の命題を形式化し、最初の3つの命題を（取り消されていない）前提として使用し、最後の行が結論となるような自然演繹法による証明を示しなさい。

   -  若くて健康な人なら誰でも野球が好きだ。
   -  活発に活動している人は皆、健康です。
   -  誰かが若く、活発だ。
   -  だから、誰かが野球が好きなのだ。

   「若い」には\ :math:`Y(x)`\ 、『健康である』には\ :math:`H(x)`\ 、『活発である』には\ :math:`A(x)`\ 、『野球が好きである』には\ :math:`B(x)`\ を使用してください。

#. :numref:`equality`\ に記載されている等式の規則を用いて、\ :math:`\forall x, y, z \; (x = z \to (y = z \to x = y))`\ の自然演繹による証明を示しなさい。

#. これら2つの仮定のみを使用して（新たな等式規則は一切使用しないで）、\ :math:`\forall x, y \; (x = y \to y = x)`\ の自然演繹による証明を示しなさい。

   -  :math:`\forall x \; (x = x)`
   -  :math:`\forall u, v, w \; (u = w \to (v = w \to u = v))`

   （ヒント：\ :math:`u`\ 、\ :math:`v`\ 、\ :math:`w`\ の値を選ぶ際には慎重に行ってください。前回の宿題のように、すべての普遍量化子を一度に設定することも可能です。）

#. :math:`\neg \exists x \; (A(x) \wedge B(x)) \leftrightarrow \forall x \; (A(x) \to \neg B(x))`\ に対する自然演繹による証明を示しなさい。

#. :math:`\neg \forall x \; (A(x) \to B(x)) \leftrightarrow \exists x \; (A(x) \wedge \neg B(x))`\ に対する自然演繹による証明を示しなさい。

#. 以下の両方とも\ :math:`\exists!x \; A(x)`\ を表しており、つまり\ :math:`A(x)`\ を満たす唯一の\ :math:`x`\ が存在するという主張であることを覚えておいてください。

   -  :math:`\exists x \; (A(x) \wedge \forall y \; (A(y) \to y = x))`
   -  :math:`\exists x \; A(x) \wedge \forall y \; \forall y' \; (A(y) \wedge A(y') \to y = y')`

   以下のことをしてください。

   -  第一の命題を仮定として、第二の命題について自然演繹による証明を示しなさい。
   -  第二の命題を仮定として、第一の命題に対する自然演繹による証明を示しなさい。

   （注意：これらはかなり長文です。）
