.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

命題論理の自然演繹
==================

前章で議論された内容を振り返ると、直感的に言って、ある推論は有効であり、ある推論は有効ではないことがわかる。例えば、論理的な推論の過程で「\ :math:`A`\ および\ :math:`B`\ 」が成立している場合、\ :math:`B`\ と結論づけるのは全く理にかなっている。また、「\ :math:`A`\ 」「\ :math:`B`\ 」、そして「\ :math:`A`\ および\ :math:`B`\ であれば\ :math:`C`\ になる」という条件が成立している場合、\ :math:`C`\ と結論づけるのも妥当だ。一方で、「\ :math:`A`\ または\ :math:`B`\ 」が成立しているだけでは、さらなる情報がなければ\ :math:`B`\ と結論づける根拠はない。

記号論理学の課題は、どの推論が妥当であり、なぜそうであるのかを説明する、精密な数学的理論を構築することである。妥当性という概念を明確にするためには、一般的に2つのアプローチがある。本章では、\ *演繹的*\ アプローチについて考察する。つまり、ある推論が妥当であるとは、そこに含まれる論理的用語の意味を反映した基本的な推論規則によって正当化される場合である。\ :numref:`第%s章 <semantics_of_propositional_logic>`\ では、「意味論的」アプローチについても考察する。このアプローチによれば、ある推論が妥当であるとは、真の仮説から常に真の結論が導かれるというパターンの一例である場合である。

.. _derivations_in_natural_deduction:

自然演繹における導出
--------------------

命題論理の言語を用いれば、\ :math:`A, B, C, \ldots`\ といった命題変数から、\ :math:`\to`\ 、\ :math:`\wedge`\ 、\ :math:`\vee`\ 、\ :math:`\neg`\ といった命題結合子を使って式を構築することができる。ここでは、命題式を\ *証明*\ するために使用できる形式的な演繹システムについて考えていく。このようなシステムはいくつも存在するが、ここで使用するのは1930年代にゲルハルト・ゲンツェンによって考案された「自然演繹」と呼ばれるものである。

自然演繹において、すべての証明は\ *仮定*\ から導かれるものである。つまり、あらゆる証明には有限個の仮定\ :math:`\{ B, C, \ldots \}`\ と結論\ :math:`A`\ が存在し、その証明が示すのは\ :math:`A`\ が\ :math:`B, C, \ldots`\ から導かれるということである。

公式と同様に、証明も規則に従ってより小さな証明を組み合わせることで構築される。例えば、「連言導入規則」の読み方などもそうだ。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.1.png">

.. raw:: latex

   \begin{center}
   \AXM{A}
   \AXM{B}
   \BIM{A \wedge B}
   \DP
   \end{center}

以下の通りです。ある仮説から\ :math:`A`\ の証明\ :math:`P_1`\ が得られ、また別の仮説から\ :math:`B`\ の証明\ :math:`P_2`\ が得られている場合、この規則を用いてそれらを組み合わせることで、\ :math:`P_1`\ にあるすべての仮説と\ :math:`P_2`\ にあるすべての仮説を一緒に使用した\ :math:`A \wedge B`\ の証明を得ることができます。例えば、\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ という3つの仮説から\ :math:`(A \wedge B) \wedge (A \wedge C)`\ の証明を得る場合がこれに該当します。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.2.png">

.. raw:: latex

   \begin{center}
   \AXM{A}
   \AXM{B}
   \BIM{A \wedge B}
   \AXM{A}
   \AXM{C}
   \BIM{A \wedge C}
   \BIM{(A \wedge B) \wedge (A \wedge C)}
   \DP
   \end{center}

自然演繹法のいくつかの説明方法では、証明は一連の行として記述され、各行はその根拠となる前の行を参照することができる。しかしここでは、各推論の前提が結論のすぐ上に表示される、厳格な二次元図式的表記方法を採用する。これにより、証明を簡単に確認し、その正しさをチェックすることができる。なぜなら、各推論は、特定の公式を用いて規則を適用した結果でなければならないからだ。

自然演繹を混乱させる要因の一つは、このような方法で証明を組み立てると、仮説が取り除かれる、あるいは私たちの言葉で言えば「キャンセル」されるという点だ。例えば、最後の証明に「含意導入規則」を適用することで、\ :math:`A`\ と\ :math:`C`\ という\ *2つ*\ の仮説のみから、\ :math:`B \to (A \wedge B) \wedge (A \wedge C)`\ の証明を得ることができる。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.3.png">

.. raw:: latex

   \begin{center}
   \AXM{A}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \BIM{A \wedge B}
   \AXM{A}
   \AXM{C}
   \BIM{A \wedge C}
   \BIM{(A \wedge B) \wedge (A \wedge C)}
   \RLM{1}
   \UIM{B \to (A \wedge B) \wedge (A \wedge C)}
   \DP
   \end{center}

ここでは、仮説\ :math:`B`\ が破棄された箇所を示すためにラベル「1」を使用しています。他のラベルを使用しても構いませんが、この目的のためには数字を使うことが多いです。

仮説\ :math:`A`\ を否定し続けることができる。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.4.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \BIM{A \wedge B}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \AXM{C}
   \BIM{A \wedge C}
   \BIM{(A \wedge B) \wedge (A \wedge C)}
   \RLM{1}
   \UIM{B \to (A \wedge B) \wedge (A \wedge C)}
   \RLM{2}
   \UIM{A \to (B \to (A \wedge B) \wedge (A \wedge C))}
   \DP
   \end{center}

この結果は、仮説\ :math:`C`\ のみを用いた証明となる。この仮説をさらに除外してもよいのだ。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.5.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \BIM{A \wedge B}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \AXM{}
   \RLM{3}
   \UIM{C}
   \BIM{A \wedge C}
   \BIM{(A \wedge B) \wedge (A \wedge C)}
   \RLM{1}
   \UIM{B \to (A \wedge B) \wedge (A \wedge C)}
   \RLM{2}
   \UIM{A \to (B \to (A \wedge B) \wedge (A \wedge C))}
   \RLM{3}
   \UIM{C \to (A \to (B \to (A \wedge B) \wedge (A \wedge C)))}
   \DP
   \end{center}

この証明法では、まったく仮説を用いていない。つまり、結論を直接導き出しているのだ。

第二段階で、仮説\ :math:`A`\ の「2つのコピー」を取り消したことに注意してください。自然演繹では、どの仮説を取り消すかを自由に選ぶことができる。どちらか一方だけを取り消して、もう一方の仮説をそのまま残しても構いません。実際、含意導入規則を用いて、\ *0つ*\ の仮説も取り消すことが可能だ。例えば、以下は仮説\ :math:`B`\ から仮説\ :math:`A \to B`\ を証明するための簡潔な手順である。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.6.png">

.. raw:: latex

   \begin{center}
   \AXM{B}
   \UIM{A \to B}
   \DP
   \end{center}

この証明では、\ :math:`A`\ は0枚も使用されていない。

また、\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ のような文字を命題変数として使用しているものの、上記の証明ではこれらを任意の命題式に置き換えても問題ありません。例えば、\ :math:`A`\ をどこでも\ :math:`(D \vee E)`\ という式に置き換えても、証明は正しく成立します。論理学のいくつかの解説では、命題変数と任意の命題式に異なる文字が使われていることもありますが、ここではその区別を明確にしません。\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ を命題変数と見なすことも、命題式と見なすことも、お好みに応じて構いません。もし命題変数として捉える場合は、どの規則や証明においても、各変数を別の式に置き換えても有効なものになることを覚えておいてください。

最後に、これらの例では証明を構築する出発点として特別な規則を仮定していることにも注意してください。これを「仮定規則」と呼び、その内容は次のようなものです。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.7.png">

.. raw:: latex

   \begin{center}
   \AXM{A}
   \DP
   \end{center}

つまり、いつでも単純に式\ :math:`A`\ を仮定しても構わないのだ。式\ :math:`A`\ 一つだけで一行の証明が構成され、この証明の読み方は次の通りだ：式\ :math:`A`\ を仮定することで、式\ :math:`A`\ が証明された。

残りの推論規則については前章で説明したので、ここでその要約を行う。

.. include:: inference_rules_for_propositional_logic.rst

例
---

さらにいくつか、自然演繹法による証明の例を見てみましょう。各例において、使用されている公式が何を意味しているのか、そして各ステップでどの推論規則が適用されているのかを考えてみてください。また、各段階でどの仮定が取り消されているのかにも注意深く目を向けてください。この推論構造のどのノードを見ても、その時点で確立されているのは、そのノードよりも上位にある、まだ取り消されていないすべての仮定からその主張が導き出されるということです。

以下は、\ :math:`A \to B`\ および\ :math:`B \to C`\ から\ :math:`A \to C`\ を証明するものである：

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.15.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{1}
   \UIM{A}
   \AXM{A \to B}
   \BIM{B}
   \AXM{B \to C}
   \BIM{C}
   \RLM{1}
   \UIM{A \to C}
   \DP
   \end{center}

直感的に考えると、この公式は…

.. math::

   (A \to B) \wedge (B \to C) \to (A \to C)

前の証明で導かれた結論を内面化する。\ :math:`\wedge`\ 記号は仮説を組み合わせるために、\ :math:`\to`\ 記号は右辺が左辺から導かれることを示すために使用される。以下にその公式の証明を示す。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.16.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{1}
   \UIM{A}
   \AXM{}
   \RLM{2}
   \UIM{(A \to B) \wedge (B \to C)}
   \UIM{A \to B}
   \BIM{B}
   \AXM{}
   \RLM{2}
   \UIM{(A \to B) \wedge (B \to C)}
   \UIM{B \to C}
   \BIM{C}
   \RLM{1}
   \UIM{A \to C}
   \RLM{2}
   \UIM{(A \to B) \wedge (B \to C) \to (A \to C)}
   \DP
   \end{center}

次の証明は、結論\ :math:`C`\ が\ :math:`A`\ および\ :math:`B`\ から導かれるならば、それはこれらの命題の連言からも導かれることを示している。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.17.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{A \to (B \to C)}
   \AXM{}
   \RLM{1}
   \UIM{A \wedge B}
   \UIM{A}
   \BIM{B \to C}
   \AXM{}
   \RLM{1}
   \UIM{A \wedge B}
   \UIM{B}
   \BIM{C}
   \RLM{1}
   \UIM{A \wedge B \to C}
   \RLM{2}
   \UIM{(A \to (B \to C)) \to
   (A \wedge B \to C)}
   \DP
   \end{center}

次の証明の結論は、\ :math:`A`\ または\ :math:`B`\ のいずれかが真でない場合、それらは両方とも偽であると解釈できる。これは否定の規則がどのように使われているかを示している。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.19.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{3}
   \UIM{\neg (A \vee B)}
   \AXM{}
   \RLM{1}
   \UIM{A}
   \UIM{A \vee B}
   \BIM{\bot}
   \RLM{1}
   \UIM{\neg A}
   \AXM{}
   \RLM{3}
   \UIM{\neg (A \vee B)}
   \AXM{}
   \RLM{2}
   \UIM{B}
   \UIM{A \vee B}
   \BIM{\bot}
   \RLM{2}
   \UIM{\neg B}
   \BIM{\neg A \wedge \neg B}
   \RLM{3}
   \UIM{\neg (A \vee B) \to \neg A \wedge \neg B}
   \DP
   \end{center}

最後に、次の2つの例は「ex falso」ルールの使用法を示している。最初の例では、任意の式\ :math:`B`\ を\ :math:`\neg A`\ および\ :math:`A`\ から導き出している。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.20.png">

.. raw:: latex

   \begin{center}
   \AXM{\neg A}
   \AXM{A}
   \BIM{\bot}
   \UIM{B}
   \DP
   \end{center}

2つ目の例は、\ :math:`B`\ が\ :math:`A`\ および\ :math:`\neg A \vee B`\ から導かれることを示している。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.21.png">

.. raw:: latex

   \begin{center}
   \AXM{\neg A \vee B}
   \AXM{}
   \RLM{1}
   \UIM{\neg A}
   \AXM{A}
   \BIM{\bot}
   \UIM{B}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \RLM{1}
   \TIM{B}
   \DP
   \end{center}

一部の証明システムでは、これらの規則はそのシステムの構成要素として扱われている。しかし、私たちのシステムにおいてはそうする必要はない。これら2つの例から明らかなように、これらの規則は他の規則から\ *導き出す*\ ことができるのだ。

.. _forward_and_backward_reasoning:

前向き推論と後ろ向き推論
------------------------

自然演繹法は、例えば前章で取り上げた論理パズルを解く際に私たちが用いる推論や議論のパターンを理想化して表現するものである。明らかな違いがある。自然演繹法による証明は記号や二次元図で表されるのに対し、私たちの非形式的な議論は言葉や段落で書かれる。このモデルが何を捉えているのかを深く考えることは意義深い。自然演繹法は、私たちの論理的な議論の\ *形式*\ や\ *構造*\ を明確にし、結論を正当化するための適切な手段を記述し、私たちが用いる規則がなぜ有効なのかを説明することを目的としているのである。

自然演繹法による証明の構築は混乱を招くことがあるが、なぜそれが混乱を招くのかを考えることは役立つ。例えば、自然演繹法が論理的推論にとって適切なモデルではないと判断することもできる。あるいは、自然演繹法が混乱を招くその特徴こそが、通常の論証について何か興味深いことを教えてくれるのだと結論づけることもできる。

「公式」な記述によれば、自然演繹による証明とは、より小さな証明を組み合わせてより大きな証明を構築するものである。\ :math:`A \wedge B \to B \wedge A`\ を証明するためには、まず仮定\ :math:`A \wedge B`\ から出発する。次に、以下の2つの証明をそれぞれ別々に構築する。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.22.png">

.. raw:: latex

   \begin{center}
   \AXM{A \wedge B}
   \UIM{B}
   \DP
   \quad\quad
   \AXM{A \wedge B}
   \UIM{A}
   \DP
   \end{center}

次に、これら2つの証明を用いて、以下の証明を構築する。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.23.png">

.. raw:: latex

   \begin{center}
   \AXM{A \wedge B}
   \UIM{B}
   \AXM{A \wedge B}
   \UIM{A}
   \BIM{B \wedge A}
   \DP
   \end{center}

最後に、この証明に「含意導入規則」を適用することで仮説を取り除き、望ましい結論を得ることができる。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.24.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{1}
   \UIM{A \wedge B}
   \UIM{B}
   \AXM{}
   \RLM{1}
   \UIM{A \wedge B}
   \UIM{A}
   \BIM{B \wedge A}
   \RLM{1}
   \UIM{A \wedge B \to B \wedge A}
   \DP
   \end{center}

このプロセスは、非公式な議論で起こることと似ています。つまり、いくつかの仮説から始めて、それに基づいて結論に向かって進んでいくのです。

----

スーザンが背が高く、ジョンが幸せであるとしよう。

そして特に、ジョンはとても嬉しそうだ。

また、スーザンは背が高いです。

つまり、ジョンは幸せで、スーザンは背が高いのだ。

したがって、スーザンが背が高く、ジョンが幸せであれば、ジョンは幸せでありスーザンも背が高いということを証明したのだ。

----

しかし、自然演繹による証明を「読む」際には、多くの場合逆順に読む。まず、証明されようとしている命題を最下部に置き、それを証明するために使用された規則を確認し、その規則がどのような前提を要求しているかを見る。次に、それらの前提がどのように証明されているかを確認する、といった具合だ。同様に、自然演繹による証明を「構築する」際にも、通常は逆順に進める。つまり、証明しようとしている命題から始め、それを最下部に置き、適用可能な規則を探すのだ。

時には、そのプロセスがうまく機能しないこともある。例えば、目標が単一の命題変数\ :math:`A`\ だけである場合を考えてみよう。適用可能な導入規則は存在しないため、\ :math:`A`\ が仮説でない限り、消去規則を用いてその目標を導き出さなければならない。しかし、この場合問題の性質が不明確になってしまう。なぜなら、\ :math:`A`\ が\ :math:`A \wedge B`\ に対して「和の消去規則」を適用した結果である可能性もあれば、\ :math:`C`\ および\ :math:`C \to A`\ に対して「含意の消去規則」を適用した結果である可能性もあるからだ。このような場合には、仮説を確認した上で、さらに処理を進めていく必要がある。例えば、仮説が\ :math:`C`\ および\ :math:`C \to A \wedge B`\ である場合、それらをもとに\ :math:`A \wedge B`\ および\ :math:`A`\ を導き出すことができるだろう。

したがって、自然演繹法において定理を証明するための一般的なヒューリスティックが存在するのである。

#. まず、結論から逆方向に考えていき、導入規則を用いてください。例えば、\ :math:`A \to B`\ の形をした命題を証明しようとしている場合は、仮説のリストに\ :math:`A`\ を加え、\ :math:`B`\ を導き出そうとしてください。\ :math:`A \wedge B`\ の形をした命題を証明しようとしている場合は、「連言導入規則」を使って課題を\ :math:`A`\ の証明に、さらに\ :math:`B`\ の証明に縮小していきましょう。

#. 最初のステップでやるべきことがなくなった場合は、排除規則を用いて前進してください。仮説\ :math:`A \to B`\ と\ :math:`A`\ がある場合は、モドゥス・ポネンスを適用して\ :math:`B`\ を導き出してください。仮説\ :math:`A \vee B`\ がある場合は、論理的排他を用いてケース分けを行い、一方のケースでは\ :math:`A`\ を、もう一方のケースでは\ :math:`B`\ を考慮してください。

:numref:`第%s章 <classical_reasoning>`\ では、このリストにもう一つ要素を加える。他のすべての方法がうまくいかない場合は、背理法を試してみるのだ。

前進的な推論と後退的な推論の間の緊張関係は、非公式な議論においても、数学をはじめとする他の分野においても見られる。定理を証明する際には、通常、仮定や前提、定義、そして既存の知識を用いて前進的に推論を進める。しかし同時に、目指す目標も常に頭に留めておくことで、その前進的な推論の意味を理解するのに役立つのだ。

インタラクティブな定理証明に目を向けると、\ *Lean*\ には前進的推論と後退的推論の両方をサポートするメカニズムが備わっていることがわかる。これらは、非形式的な論証スタイルと自然演繹モデルとの間の橋渡しを果たし、何が起きているのかをより明確に理解するのに役立つ。

自然演繹におけるもう一つの混乱を招く特徴は、すべての仮定には「有効範囲」が存在するという点である。つまり、証明の中で特定の範囲内でのみ、その仮定を使用することができるのだ。もちろん、これは非形式的な数学的議論においても同様に見られる特徴である。例えば、次のような文章を考えてみよう。「\ :math:`x`\ を100未満の任意の数とする。\ :math:`x`\ は至多5つの素因数を持つ。したがって、100未満のすべての数は至多5つの因数を持つことが証明された。」この文章において、「\ :math:`x`\ 」という参照、およびそれが100未満であるという仮定は、その文章の範囲内でのみ有効である。もし次の段落で「今度は\ :math:`x`\ を100を超える任意の数とする」という文が始まれば、もちろん「\ :math:`x`\ が100未満である」という仮定はもはや適用されなくなるのだ。

自然演繹法においては、仮説はそれが仮定された時点から、取り消される時点まで有効なものとされる。インタラクティブな定理証明言語にも、参照や仮説の範囲を決定するためのメカニズムが備わっており、これらもまた、非形式数学における範囲決定の問題を明らかにするのに役立つ。

場合分けによる推論
------------------

選言を除去するための規則は少し複雑に思えるが、例を挙げることでその意味を理解することができる。以下の非形式的な議論を考えてみよう。

----

ジョージは家にいるか、キャンパスにいるかのどちらかだ。

もし家にいるなら、勉強をしているはずだ。

もし彼がキャンパスにいるなら、きっと友達と一緒にいるはずだ。

だからジョージは、勉強をしているか、友達と一緒にいるかのどちらかだ。

----

:math:`A`\ を「ジョージが家にいる」という命題とし、\ :math:`B`\ を「ジョージがキャンパスにいる」という命題とし、\ :math:`C`\ を「ジョージが勉強している」という命題とし、\ :math:`D`\ を「ジョージが友達と一緒にいる」という命題とする。すると、上述の論理構造は次のようになる：\ :math:`A \vee B`\ 、\ :math:`A \to C`\ 、\ :math:`B \to D`\ から\ :math:`C \vee D`\ を導き出す。自然演繹においては、このような結論を一歩で導き出すことはできないが、適切な証明として構築するのにそれほど多くの手間はかからない。非形式的に言えば、次のような議論を進めなければならないのだ。

----

ジョルジュは家にいるか、キャンパスにいるかのどちらかだ。

    ケース1：もし彼が家にいるとしたら、家にいる場合は必ず勉強しているとわかっている。したがって、この場合、彼は勉強している。つまり、この場合、彼は勉強しているか、友達と一緒にいるかのどちらかだ。

    ケース2：もし彼がキャンパス内にいるとしたら、キャンパス内にいる場合は必ず友人たちと一緒にいることになる。したがって、この場合、彼は友人たちと一緒にいることになる。つまり、この場合、彼は勉強をしているか、友人たちと一緒にいるかのどちらかだ。

とにかく、ジョージは勉強をしているか、友達と一緒にいるかのどちらかだ。

----

自然演繹による証明の仕方は以下の通りである。

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.25.png">

.. raw:: latex

   \begin{center}
   \AXM{A \vee B}
   \AXM{A \to C}
   \AXM{}
   \RLM{1}
   \UIM{A}
   \BIM{C}
   \UIM{C \vee D}
   \AXM{B \to D}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \BIM{D}
   \UIM{C \vee D}
   \RLM{1}
   \TIM{C \vee D}
   \DP
   \end{center}

この証明の構造が、その上に述べられた非形式的なケースベースの議論をどのように反映しているかを考えてみるべきだ。

別の例として、\ :math:`A \wedge (B \vee C) \to (A \wedge B) \vee (A \wedge C)`\ の証明は以下の通りです：

.. raw:: html

   <img src="_static/natural_deduction_for_propositional_logic.18.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{A \wedge (B \vee C)}
   \UIM{B \vee C}
   \AXM{}
   \RLM{2}
   \UIM{A \wedge (B \vee C)}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \BIM{A \wedge B}
   \UIM{(A \wedge B) \vee (A \wedge C)}
   \AXM{}
   \RLM{2}
   \UIM{A \wedge (B \vee C)}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{C}
   \BIM{A \wedge C}
   \UIM{(A \wedge B) \vee (A \wedge C)}
   \RLM{1}
   \TIM{(A \wedge B) \vee (A \wedge C)}
   \RLM{2}
   \UIM{(A \wedge (B \vee C)) \to ((A \wedge B) \vee (A \wedge C))}
   \DP
   \end{center}


論理式の同値関係
----------------

二つの命題式\ :math:`A`\ と\ :math:`B`\ が\ *論理的に等価*\ であるとは、\ :math:`A \leftrightarrow B`\ が証明可能である場合を指す。論理的等価性とは、代数学における\ :math:`x + y = y + x`\ のような恒等性に類似する概念である。特に、二つの命題式が等価であれば、どのような命題式においても一方をもう一方に置き換えても結果は依然として等価であることが示せる。（一部の証明システムではこれを基本規則として採用しており、対話型定理証明器もこれに対応しているが、自然演繹の基本的な規則としては扱わない。）

参考までに、以下にはよく使われる命題の同値関係や、注目すべきいくつかの公式を挙げています。なぜこれらの公式が直感的に真であるべきかを考えてみてください。

#. :math:`\wedge`\ の交換律：\ :math:`A \wedge B \leftrightarrow B \wedge A`
#. :math:`\vee`\ の交換律：\ :math:`A \vee B \leftrightarrow B \vee A`
#. :math:`\wedge`\ の結合律：\ :math:`(A \wedge B) \wedge C \leftrightarrow A \wedge (B \wedge C)`
#. :math:`\vee`\ と\ :math:`(A \vee B) \vee C \leftrightarrow A \vee (B \vee C)`\ の結合律
#. :math:`\wedge`\ が\ :math:`\vee`\ に対して持つ分配律：\ :math:`A \wedge (B \vee C) \leftrightarrow (A \wedge B) \vee (A \wedge C)`
#. :math:`\vee`\ が\ :math:`\wedge`\ に対して持つ分配律：\ :math:`A \vee (B \wedge C) \leftrightarrow (A \vee B) \wedge (A \vee C)`
#. :math:`(A \to (B \to C)) \leftrightarrow (A \wedge B \to C)`.
#. :math:`(A \to B) \to ((B \to C) \to (A \to C))`
#. :math:`((A \vee B) \to C) \leftrightarrow (A \to C) \wedge (B \to C)`
#. :math:`\neg (A \vee B) \leftrightarrow \neg A \wedge \neg B`
#. :math:`\neg (A \wedge B) \leftrightarrow \neg A \vee \neg B`
#. :math:`\neg (A \wedge \neg A)`
#. :math:`\neg (A \to B) \leftrightarrow A \wedge \neg B`
#. :math:`\neg A \to (A \to B)`
#. :math:`(\neg A \vee B) \leftrightarrow (A \to B)`
#. :math:`A \vee \bot \leftrightarrow A`
#. :math:`A \wedge \bot \leftrightarrow \bot`
#. :math:`A \vee \neg A`
#. :math:`\neg (A \leftrightarrow \neg A)`
#. :math:`(A \to B) \leftrightarrow (\neg B \to \neg A)`
#. :math:`(A \to C \vee D) \to ((A \to C) \vee (A \to D))`
#. :math:`(((A \to B) \to A) \to A)`

これらすべては、\ :numref:`derivations_in_natural_deduction`\ に記載されている基本規則を用いて自然演繹によって導き出すことができる。しかし、その中には\ *還元法*\ 、すなわち背理法を用いる必要があるものもある。この還元法については、まだ詳細には議論していない。この規則の使用法や、古典論理学におけるその他の論理パターンについては、\ :numref:`第%s章 <classical_reasoning>`\ で詳しく説明する。

演習問題
--------

自然演繹によって証明を構築する際には、\ :numref:`derivations_in_natural_deduction`\ に記載されている規則のみを使用してください。

#. 仮定\ :math:`B \wedge A`\ から\ :math:`A \wedge B`\ を自然演繹によって証明せよ。

#. 仮定\ :math:`Q`\ から\ :math:`(Q \to R) \to R`\ を自然演繹によって証明せよ。

#. :math:`\neg (A \wedge B) \to (A \to \neg B)`\ に対する自然演繹による証明を示しなさい。

#. 仮定\ :math:`(P \wedge Q) \wedge R`\ および\ :math:`S \wedge T`\ から、\ :math:`Q \wedge S`\ を自然演繹によって証明せよ。

#. :math:`(A \to C) \wedge (B \to \neg C) \to \neg (A \wedge B)`\ の自然演繹による証明を示しなさい。

#. :math:`(A \wedge B) \to ((A \to C) \to \neg (B \to \neg C))`\ の自然演繹による証明を示しなさい。

#. 前章の演習問題3をもう一度見てみましょう。「アランはカンガルーが好き」「ベティはカエルが好き」「カールはハムスターが好き」という文をそれぞれ命題変数\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ で表し、これら3つの命題を記号式で表現した上で、自然演繹によって矛盾を導き出してください。

#. :math:`A \vee B \to B \vee A`\ に対する自然演繹による証明を示しなさい。

#. :math:`\neg A \wedge \neg B \to \neg (A \vee B)`\ に対する自然演繹による証明を示しなさい。

#. :math:`\neg A \vee \neg B`\ から\ :math:`\neg (A \wedge B)`\ を自然演繹によって証明せよ。（背理法を使用する必要はない。）

#. :math:`\neg (A \leftrightarrow \neg A)`\ の自然演繹による証明を示しなさい。

#. 仮定\ :math:`A \leftrightarrow B`\ から\ :math:`(\neg A \leftrightarrow \neg B)`\ を自然演繹によって証明せよ。

#. 仮定\ :math:`(P \vee Q) \to R`\ から\ :math:`P \to R`\ を自然演繹によって証明せよ。これは\ :math:`((P \vee Q) \to R) \to (P \to R)`\ の証明とどのように異なるのか？

#. 仮定\ :math:`A \vee B`\ から\ :math:`C \to (A \vee B) \wedge C`\ を自然演繹によって証明せよ。

#. 仮定\ :math:`W \to X`\ および\ :math:`Y \to Z`\ から、\ :math:`W \vee Y \to X \vee Z`\ を自然演繹によって証明せよ。

#. :math:`(A \vee (B \wedge A)) \to A`\ の自然演繹による証明を示しなさい。
