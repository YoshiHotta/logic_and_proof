.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

.. _classical_reasoning:

古典論理による推論
==================

これまでに見てきた命題論理のすべての規則を取り上げ、\ *反証法*\ を除外すると、いわゆる\ *直観主義論理*\ が得られる（より一般的な用語として\ *構成的論理*\ とも呼ばれる）。直観主義論理では、証明を計算論的な観点から捉えることが可能である。例えば、\ :math:`A \wedge B`\ の証明とは\ :math:`A`\ の証明と\ :math:`B`\ の証明が組み合わさったものであり、\ :math:`A \to B`\ の証明とは\ :math:`A`\ に関する証拠を\ :math:`B`\ に関する証拠に変換する手順であり、\ :math:`A \vee B`\ の証明とはそのいずれか一方の証明であり、どちらであるかが明示されている。\ *ex falso*\ という規則が意味をなすのは、偽りを証明することは不可能だという前提があるからであり、これは空のデータ型に似ている。

背理法は、この世界観にはあまり適合していない。\ :math:`\neg A`\ に基づいて矛盾を証明したとしても、それによって\ :math:`A`\ が証明されるわけではないのだ。背理法を用いることで、以下の法則、すなわち「排中律」\ :math:`\forall A, A \vee \neg A`\ を証明することができる。計算論的な観点から見れば、これはすべての命題\ :math:`A`\ について、\ :math:`A`\ が真であるかどうかを判断できるということを意味している。

古典的な推論法では、\ *反証法*\ を用いることが許されており、これによって論理にいくつかの原則が導入される。これらの原則は推論を簡略化するために利用することができる。この章では、これらの原則について考察し、それらが基本的な規則からどのように導き出されるのかを見ていく。

背理法
------

自然演繹法において、背理法による証明は以下のパターンで表現されることを覚えておいてください。

.. raw:: html

   <img src="_static/classical_reasoning.1.png">

.. raw:: latex

   \begin{prooftree}
   \AXM{}
   \RLM{1}
   \UIM{\neg A}
   \noLine
   \UIM{\vdots}
   \noLine
   \UIM{\bot}
   \RLM{1}
   \UIM{A}
   \end{prooftree}

仮定\ :math:`\neg A`\ は最終的な推論の段階で取り消される。

リーンでは、この推論手法は\ ``byContradiction``\ と呼ばれており、これが古典的なルールであるため、利用可能になる前に\ ``open Classical``\ というコマンドを使用する必要がある。そうすることで、この推論パターンは以下のように表現される。

.. code-block:: lean

    section
    open Classical
    variable (A : Prop)

    example : A :=
    byContradiction
      (fun h : ¬ A ↦ show False from sorry)

    end

この規則がもたらす最も重要な結果の一つは、前述したような「排中律」と呼ばれる古典的な原理である。これは、すべての\ :math:`A`\ について以下の式が成り立つと主張するものである：\ :math:`A \vee \neg A`\ 。Leanではこの法則を\ ``em``\ と表記する。数学的な論証においては、証明を\ :math:`A`\ を仮定した場合と\ :math:`\neg A`\ を仮定した場合の二つのケースに分けて行うことがよくある。このとき、選言に対する排除規則を用いることで、\ :math:`A \vee \neg A`\ を使用することに等しくなり、これこそが特定の\ :math:`A`\ に対する排中律の適用例である。

以下は、自然演繹において背理法を用いた\ ``em``\ の証明である。

.. raw:: html

   <img src="_static/classical_reasoning.3.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{\neg (A \vee \neg A)}
   \AXM{}
   \RLM{2}
   \UIM{\neg (A \vee \neg A)}
   \AXM{}
   \RLM{1}
   \UIM{A}
   \UIM{A \vee \neg A}
   \BIM{\bot}
   \RLM{1}
   \UIM{\neg A}
   \UIM{A \vee \neg A}
   \BIM{\bot}
   \RLM{2}
   \UIM{A \vee \neg A}
   \DP
   \end{center}

同じ証明をLeanで表現したものがこちらです。

.. code-block:: lean

    section
    open Classical

    example : A ∨ ¬ A := by
      apply byContradiction
      intro (h1 : ¬ (A ∨ ¬ A))
      have h2 : ¬ A := by
        intro (h3 : A)
        have h4 : A ∨ ¬ A := Or.inl h3
        show False
        exact h1 h4
      have h5 : A ∨ ¬ A := Or.inr h2
      show False
      exact h1 h5

    end

この原理は\ *排中律*\ と呼ばれる。命題\ ``A``\ は真か偽かのどちらかで、中間の場合がないからである。Lean のライブラリーでは、名称を略してこの定理を\ ``em``\ と呼ぶ。任意の命題\ ``A``\ に対し、\ ``em A``\ は\ ``A ∨ ¬ A``\ の証明である。\ ``Classical``\ が開かれていれば、いつでも使える。

.. code-block:: lean

    section
    open Classical

    example (A : Prop) : A ∨ ¬ A :=
    Or.elim (em A)
      (fun _ : A ↦ Or.inl ‹A›)
      (fun _ : ¬ A ↦ Or.inr ‹¬A›)
    end

あるいは、もっと簡単に言えば：

.. code-block:: lean

    section
    open Classical

    example (A : Prop) : A ∨ ¬ A :=
    em A

    end

実際には、逆の方向からアプローチすることもできる。つまり、排中律を用いて背理法による証明の正当性を論じることもできる。練習問題では、このようなアプローチが求められている。

背理法もまた、原理\ :math:`\neg \neg A \leftrightarrow A`\ と等価である。右から左への含意関係は直観主義的に成り立つが、もう一方の含意関係は古典的なものであり、「二重否定除去法」として知られている。以下に自然演繹による証明を示す：

.. raw:: html

   <img src="_static/classical_reasoning.4.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{2}
   \UIM{\neg \neg A}
   \AXM{}
   \RLM{1}
   \UIM{\neg A}
   \BIM{\bot}
   \RLM{1}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{\neg A}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \BIM{\bot}
   \RLM{1}
   \UIM{\neg \neg A}
   \RLM{2}
   \BIM{\neg \neg A \leftrightarrow A}
   \DP
   \end{center}

そして、こちらがLeanにおける対応する証明です：

.. code-block:: lean

    section
    open Classical

    example (A : Prop) : ¬ ¬ A ↔ A :=
    Iff.intro
      (fun h1 : ¬ ¬ A ↦
        show A from byContradiction
          (fun h2 : ¬ A ↦
            show False from h1 h2))
      (fun h1 : A ↦
        show ¬ ¬ A from fun h2 : ¬ A ↦ h2 h1)

    end

次のセクションでは、いくつかの古典的な規則や等価性を導き出していく。これらを証明するのはかなり難しい。一般的に、自然演繹において古典的な推論手法を用いるためには、\ :numref:`forward_and_backward_reasoning`\ で示された一般的なヒューリスティックを以下のように拡張する必要がある。

#. まず、結論から逆に考え、導入規則を用いていきましょう。
#. 最初のステップでやることがなくなったら、排除法を使って前に進んでいきましょう。
#. 他の方法がすべてうまくいかない場合は、背理法による証明を使いましょう。

時には背理法による証明が必要になることもあるが、そうでない場合には直接的な証明の方がより有益であることもある。例えば、\ :math:`A \wedge B \wedge C \to D`\ を証明したいとしよう。直接的な証明では、\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ を仮定し、\ :math:`D`\ へと導いていく。その過程で\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ から派生する他の結果も得られるが、これらは他の文脈で役立つ可能性がある。一方、背理法を用いる場合は、\ :math:`A`\ 、\ :math:`B`\ 、\ :math:`C`\ 、\ :math:`\neg D`\ を仮定し、\ :math:`\bot`\ を証明しようとする。この場合、我々は矛盾した仮定の下で議論を進めていることになり、そのような方法で得られる補助的な結果も、最終的には\ :math:`\bot`\ が仮定から導かれるという事実に飲み込まれてしまうのだ。

古典論理のいくつかの原理
------------------------

すでに見てきたように、\ :math:`A \vee \neg A`\ および\ :math:`\neg \neg A \leftrightarrow A`\ は古典的命題論理における2つの重要な定理である。この節では、さらに多くの定理、規則、および等価性について説明する。そのうちいくつかはここで証明されるが、大部分は演習問題に委ねられる。通常の数学においては、これらはほとんど説明なしに使われている。しかし、これらすべてが古典的な自然演繹の基本規則を用いて正当化できるということを知っておくとよいだろう。

:math:`A \to B`\ が任意の含意である場合、主張\ :math:`\neg B \to \neg A`\ は「逆含意」と呼ばれる。すべての含意はその逆含意を意味し、逆方向も古典的な意味では成り立つ。

.. raw:: html

   <img src="_static/classical_reasoning.5.png">

.. raw:: latex

   \begin{center}
   \AXM{\neg B \to \neg A}
   \AXM{}
   \RLM{1}
   \UIM{\neg B}
   \BIM{\neg A}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \BIM{\bot}
   \RLM{1}
   \UIM{B}
   \RLM{2}
   \UIM{A \to B}
   \DP
   \end{center}

もう一つ例を挙げましょう。直感的に考えると、「AならばB」と主張することは、Aが真でBが偽であるという状況があり得ないと言っていることに等しいです。しかし、この第二の主張から第一の主張に至るためには、古典的な推論が必要になります。

.. raw:: html

   <img src="_static/classical_reasoning.6.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{3}
   \UIM{\neg (A \wedge \neg B)}
   \AXM{}
   \RLM{2}
   \UIM{A}
   \AXM{}
   \RLM{1}
   \UIM{\neg B}
   \BIM{A \wedge \neg B}
   \BIM{\bot}
   \RLM{1}
   \UIM{B}
   \RLM{2}
   \UIM{A \to B}
   \RLM{3}
   \UIM{\neg (A \wedge \neg B) \to (A \to B)}
   \DP
   \end{center}

以下は、Lean言語で記述された同じ証明です。

.. code-block:: lean

    section
    open Classical
    variable (A B : Prop)

    example (h : ¬ B → ¬ A) : A → B := by
      intro (h1 : A)
      show B
      apply byContradiction
      intro (h2 : ¬ B)
      have h3 : ¬ A := h h2
      show False
      exact h3 h1

    example (h : ¬ (A ∧ ¬ B)) : A → B := by
      intro (h1 : A)
      show B
      apply byContradiction
      intro
      have : A ∧ ¬ B := And.intro ‹A› ‹¬ B›
      show False
      exact h this

    end

2番目の例では、匿名の\ ``intro``\ と匿名の\ ``have``\ を使用しています。\ ``‹A›``\ と\ ``‹¬ B›``\ を表記するためには、\ ``\f<``\ および\ ``\f>``\ という括弧を使用し、これらは最初の仮定を参照しています。\ ``this``\ という言葉の使用は、\ ``have``\ を参照していることを意味します。

排中律を証明できることがわかっているので、古典的な証明においてそれを利用するのは便利である。以下に、\ :math:`(A \to B) \vee (B \to A)`\ の証明を含む例を示す。

.. raw:: html

   <img src="_static/classical_reasoning.6bis.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \UIM{B \vee \neg B}
   \AXM{}
   \RLM{1}
   \UIM{B}
   \UIM{A \to B}
   \UIM{(A \to B) \vee (B \to A)}
   \AXM{}
   \RLM{1}
   \UIM{\neg B}
   \AXM{}
   \RLM{2}
   \UIM{B}
   \BIM{\bot}
   \UIM{A}
   \RLM{2}
   \UIM{B \to A}
   \UIM{(A \to B) \vee (B \to A)}
   \RLM{1}
   \TIM{(A \to B) \vee (B \to A)}
   \DP
   \end{center}

以下は、Leanにおける対応する証明です：

.. code-block:: lean

    section
    open Classical

    variable (A B : Prop)

    example : (A → B) ∨ (B → A) :=
    Or.elim (em B)
      (fun h : B ↦
        have : A → B :=
          fun _ : A ↦ show B from h
        show (A → B) ∨ (B → A) from Or.inl this)
      (fun h : ¬ B ↦
        have : B → A :=
          fun _ : B ↦ have : False := h ‹B›
          show A from False.elim this
        show (A → B) ∨ (B → A) from Or.inr this)

    end

古典的な推論法を用いると、含意は選言および否定を用いて再表現することができる。

.. math::

   (A \to B) \leftrightarrow \neg A \vee B.

前方への進行には、古典的な推論が必要だ。

これらの等価性はデ・モルガンの法則として知られている。

- :math:`\neg (A \vee B) \leftrightarrow \neg A \wedge \neg B`
- :math:`\neg (A \wedge B) \leftrightarrow \neg A \vee \neg B`

これらのうちの2番目のものの前進方向を決定するには、古典的な推理が必要である。

これらの性質を利用すれば、否定を常に命題変数に還元することができる。例えば、以下のようになる。

.. raw:: html

   <img src="_static/classical_reasoning.8.png">

.. raw:: latex

   \begin{align*}
     \neg (\neg A \wedge B \to C)
       & \leftrightarrow \neg (\neg (\neg A \wedge B) \vee C) \\
       & \leftrightarrow \neg \neg (\neg A \wedge B) \wedge \neg C \\
       & \leftrightarrow \neg A \wedge B \wedge \neg C.
   \end{align*}

:math:`\wedge`\ 、\ :math:`\vee`\ 、\ :math:`\neg`\ から構成され、否定が変数にのみ現れるような式は、「否定標準形」にあると言われる。

実際には、分配律を用いることで、すべての選言項を式の外側に移すことができる。そうすると、その式は命題変数や否定された命題変数の「OR」の連なりとなる。このような式を「選言標準形」と呼ぶ。また、すべての「AND」を式の外側に移すこともできる。このような式を「論理積標準形」と呼ぶ。しかし、以下の演習例からもわかるように、式を選言標準形や論理積標準形に変換すると、式の長さが大幅に増加する場合がある。


\ ``contradiction``\ タクティク
-------------------------------

証明の過程で矛盾に遭遇した場合、つまり\ ``h1 : A``\ と\ ``h2 : ¬A``\ という前提が存在する場合には、戦略\ ``contradiction``\ を適用することができる。この戦略により、前提の中から矛盾を探し出し、もしそのような矛盾が見つかれば証明は完了する。再び先ほどの例を見てみよう。

.. code-block:: lean

    section
    open Classical

    example : A ∨ ¬ A := by
      apply byContradiction
      intro (h1 : ¬ (A ∨ ¬ A))
      have h2 : ¬ A := by
        intro (h3 : A)
        have h4 : A ∨ ¬ A := Or.inl h3
        show False
        exact h1 h4
      have h5 : A ∨ ¬ A := Or.inr h2
      show False
      exact h1 h5

    example : A ∨ ¬ A := by
      apply byContradiction
      intro (h1 : ¬ (A ∨ ¬ A))
      have h2 : ¬ A := by
        intro (h3 : A)
        have h4 : A ∨ ¬ A := Or.inl h3
        contradiction
      have h5 : A ∨ ¬ A := Or.inr h2
      contradiction

    end

``contradiction``\ の場合、矛盾を構成する変数の名前は必要ないため、それらの名前をすべて省略しても問題ありません。

.. code-block:: lean

    section
    open Classical

    example : A ∨ ¬ A := by
      apply byContradiction
      intro
      have : ¬ A := by
        intro
        have : A ∨ ¬ A := Or.inl ‹A›
        contradiction
      have : A ∨ ¬ A := Or.inr this
      contradiction

    end


演習問題
--------

#. 排中律を用い、自然演繹の他の規則を使って、反証法の規則を導き出す方法を示しなさい。つまり、\ :math:`\neg A`\ から\ :math:`\bot`\ への証明があると仮定し、\ :math:`A \vee \neg A`\ を仮説として用いながらも、RAAの規則を使用せずに、どのようにして\ :math:`A`\ へと導き出せるかを示しなさい。

#. :math:`\neg A \vee \neg B`\ から\ :math:`\neg (A \wedge B)`\ を自然演繹によって証明せよ。（背理法を使用する必要はない。）

#. :math:`\neg (A \wedge B)`\ から\ :math:`\neg A \vee \neg B`\ を自然演繹によって証明しなさい。以下のように進めることができる：

   #. まず、\ :math:`\neg (A \wedge B)`\ と\ :math:`A`\ から\ :math:`\neg B`\ を証明し、それによって\ :math:`\neg A \vee \neg B`\ も証明する。

   #. これを利用して、\ :math:`\neg (A \wedge B)`\ および\ :math:`\neg (\neg A \vee \neg B)`\ から\ :math:`\neg A`\ 、ひいては\ :math:`\neg A \vee \neg B`\ を証明してください。

   #. これを使って、\ :math:`\neg (A \wedge B)`\ と\ :math:`\neg (\neg A \vee \neg B)`\ から矛盾を導く証明を組み立てよ。

   #. 背理法を用いることで、\ :math:`\neg (A \wedge B)`\ から\ :math:`\neg A \vee \neg B`\ を証明することができる。

#. :math:`\neg P \to (Q \vee R)`\ 、\ :math:`\neg Q`\ 、\ :math:`\neg R`\ から\ :math:`P`\ を自然演繹によって証明せよ。

#. :math:`A \to B`\ から\ :math:`\neg A \vee B`\ を自然演繹によって証明しなさい。排中律を使用してもよい。

#. :math:`A \to ((A \wedge B) \vee (A \wedge \neg B))`\ の自然演繹による証明を示しなさい。排中律を使用してもよい。

#. :math:`(A \vee B) \wedge (C \vee D) \wedge (E \vee F)`\ を排他的論理形に変換してください。つまり、複数の「and」式を「or」で結んだ形に書き換えてください。

#. 以下の「sorry」を証明に置き換えることで、\ ``¬ (A ∧ B) → ¬ A ∨ ¬ B``\ を証明しなさい。

   .. code-block:: lean

        import Mathlib.Tactic

        section

        open Classical
        variable {A B C : Prop}

        -- Prove ¬ (A ∧ B) → ¬ A ∨ ¬ B by replacing the sorry's below
        -- by proofs.

        lemma step1 (h₁ : ¬ (A ∧ B)) (h₂ : A) : ¬ A ∨ ¬ B :=
        have : ¬ B := sorry
        show ¬ A ∨ ¬ B from Or.inr this

        lemma step2 (h₁ : ¬ (A ∧ B)) (h₂ : ¬ (¬ A ∨ ¬ B)) : False :=
        have : ¬ A :=
          fun _ : A ↦
          have : ¬ A ∨ ¬ B := step1 h₁ ‹A›
          show False from h₂ this
        show False from sorry

        theorem step3 (h : ¬ (A ∧ B)) : ¬ A ∨ ¬ B :=
        byContradiction
          (fun h' : ¬ (¬ A ∨ ¬ B) ↦
            show False from step2 h h')

        end

#. これらの証明をタクティックモードで完成させなさい。

   .. code-block:: lean

        section
        open Classical
        variable {A B C : Prop}

        example (h : ¬ B → ¬ A) : A → B := by
          sorry

        example (h : A → B) : ¬ A ∨ B := by
          sorry

        end
