.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

Lean における命題論理
=====================

この章では、Leanを使って証明をどのように記述するかを学びます。まずは、Lean内であらゆる自然演繹法による証明を表現できるような、純粋に機械的な記述方法から始めます。しかし、このような証明の記述方法は直感的ではなく、読みやすい証明を得ることもできません。また、規模の拡大にも向いていません。

次に、Leanが提供する、より前向きな論証スタイルをサポートするいくつかのメカニズムについて考察する。これらの証明は非形式的な証明に似ているが、自然演繹法に直接翻訳することができるため、自然演繹法とこれらの証明との関係を理解するのに役立つだろう。

命題と証明を表す式
------------------

本質的に、リーンとはいわゆる「型チェッカー」のようなものです。つまり、式を記述してシステムにその式が正しく構成されているかをチェックしてもらったり、その式がどのような型のオブジェクトを表しているかを教えてもらったりできるのです。これを試してみてください。

.. code-block:: lean

    section
    -- BEGIN
    variable (A B C : Prop)

    #check A ∧ ¬ B → C
    -- END
    end

このテキストのオンライン版では、「試してみる！」ボタンを押すと、例文がエディターウィンドウにコピーされます。その後、テキスト内のマーカー上にカーソルを合わせると、メッセージが表示されます。

例では、命題を値とする3つの変数を宣言し、Leanに\ ``A ∧ ¬ B → C``\ という式をチェックするよう依頼している。\ ``#check``\ コマンドの出力は\ ``A ∧ ¬ B → C : Prop``\ であり、これは\ ``A ∧ ¬ B → C``\ が\ ``Prop``\ 型である、つまり正しく構成された命題であることを示している。Leanにおいては、すべての正しく構成された式には型が存在する。

論理結合子はUnicodeで表記されています。以下の表は、エディタ内でこれらの記号をどのように入力できるかを示しており、本格的な方のためにASCIIコードも併記しています。

+-----------+-------------------+---------------------------------+
| Unicode   | Ascii             | Lean input                      |
+-----------+-------------------+---------------------------------+
|           | true              |                                 |
+-----------+-------------------+---------------------------------+
|           | false             |                                 |
+-----------+-------------------+---------------------------------+
| ¬         | not               | ``\not``, ``\neg``              |
+-----------+-------------------+---------------------------------+
| ∧         | /\\               | ``\and``                        |
+-----------+-------------------+---------------------------------+
| ∨         | \\/               | ``\or``                         |
+-----------+-------------------+---------------------------------+
| →         | ->                | ``\to``, ``\r``, ``\imp``       |
+-----------+-------------------+---------------------------------+
| ↔         | <->               | ``\iff``, ``\lr``               |
+-----------+-------------------+---------------------------------+
| ∀         | forall            | ``\all``                        |
+-----------+-------------------+---------------------------------+
| ∃         | exists            | ``\ex``                         |
+-----------+-------------------+---------------------------------+
| λ         | fun               | ``\lam``, ``\fun``              |
+-----------+-------------------+---------------------------------+
| ≠         | ~=                | ``\ne``                         |
+-----------+-------------------+---------------------------------+

これまで、リストの最初の7つの項目についてのみ話してきました。量化子、ラムダ関数、等式については後ほど説明します。自分でいくつかの式を入力して試してみてください。例えば、上記の例の中の変数のいずれかを\ ``D``\ に変更したり、式の中に無意味な記号を挿入したりして、Leanが返すエラーメッセージを確認してみてください。

変数を宣言するだけでなく、\ ``P``\ が\ ``A ∧ ¬ B``\ のように\ ``Prop``\ 型の式である場合、\ ``P``\ が真であるという仮説を宣言することもできます。

.. code-block:: lean

    section
    variable (A B : Prop)
    -- BEGIN
    variable (h : A ∧ ¬ B)

    #check h
    -- END
    end

正式に言えば、どんな命題もある種の「型」として捉えることができる。つまり、その命題の証明の型としてだ。仮説や前提とは、そのような型を持つ変数に過ぎない。命題変数\ ``A : Prop``\ が実際の命題の代わりに使われるように、プログラミング言語におけるブール変数が実際のブール値の代わりに使われるように、Leanにおける仮説も証明変数として表現され、仮定された命題の証明が必要な場面でいつでも使用することができるのだ。

証明を構築するというのは、正しい型を持つ式を書き出すことに他ならない。例えば、\ ``h``\ が\ ``A ∧ B``\ 型の式であるならば、\ ``And.left h``\ は\ ``A``\ 型の式であり、\ ``And.right h``\ は\ ``B``\ 型の式となる。言い換えれば、\ ``h``\ が\ ``A ∧ B``\ の証明であるならば、andに対して左消去規則を適用することで得られる証明は\ ``And.left h``\ という名前で表されるのだ。

.. raw:: html

   <img src="_static/propositional_logic_in_lean.1.png">

.. raw:: latex

   \begin{center}
   \AXM{\vdots}
   \noLine
   \UIM{P}
   \noLine
   \UIM{\vdots}
   \noLine
   \UIM{A \wedge B}
   \UIM{A}
   \DP
   \end{center}

同様に、\ ``And.right h``\ は適切な除去規則を適用することで得られる\ ``B``\ の証明である。したがって、上記の例を続けるならば、次のように書くことができる。

.. code-block:: lean

    section
    variable (A B : Prop)
    -- BEGIN
    variable (h : A ∧ ¬ B)

    #check And.left h
    #check And.right h
    -- END
    end

これら2つの式は、それぞれ次の2つの証明を表している。

.. raw:: html

   <img src="_static/propositional_logic_in_lean.2.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{h}
   \UIM{A \wedge \neg B}
   \UIM{A}
   \DP
   \quad\quad
   \AXM{}
   \RLM{h}
   \UIM{A \wedge \neg B}
   \UIM{\neg B}
   \DP
   \end{center}

このように自然演繹の証明を表現する場合、「自由に存在する」仮説というものは存在しない。すべての仮説にはラベルが付けられている。Leanでは、通常は\ ``h``\ 、\ ``h1``\ 、\ ``h2``\ などのような表現を使って仮説にラベルを付けるが、好きな識別子を使用しても構わない。

もし\ ``h1``\ が\ ``A``\ の証明であり、\ ``h2``\ が\ ``B``\ の証明であるならば、\ ``And.intro h1 h2``\ は\ ``A ∧ B``\ の証明となる。したがって、上記の例をさらに続けることができる。

.. code-block:: lean

    section
    variable (A B : Prop)
    -- BEGIN
    variable (h : A ∧ ¬ B)

    #check And.intro (And.right h) (And.left h)
    -- END

    end

これは以下の証明に対応している。

.. raw:: html

   <img src="_static/propositional_logic_in_lean.2b.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{h}
   \UIM{A \wedge \neg B}
   \UIM{\neg B}
   \AXM{}
   \RLM{h}
   \UIM{A \wedge \neg B}
   \UIM{A}
   \BIM{\neg B \wedge A}
   \DP
   \end{center}

では、「含意」についてはどうでしょうか？除去規則は非常に簡単です。\ ``h₁``\ が\ ``A → B``\ の証明であり、\ ``h₂``\ が\ ``A``\ の証明である場合、\ ``h₁ h₂``\ は\ ``B``\ の証明となります。この規則に名前を付ける必要すらありません。\ ``h₁``\ の後に\ ``h₂``\ を書くだけで、まるで前者を後者に適用しているかのようになります。もし\ ``h₁``\ と\ ``h₂``\ が複合式である場合は、それぞれの開始点と終了点を明確にするために括弧を付ける必要があります。

.. code-block:: lean

    section
    variable (A B C D : Prop)

    -- BEGIN
    variable (h1 : A → (B → C))
    variable (h2 : D → A)
    variable (h3 : D)
    variable (h4 : B)

    #check h2 h3
    #check h1 (h2 h3)
    #check (h1 (h2 h3)) h4
    -- END

    end

Leanでは、式\ ``h1 h2 h3``\ が\ ``(h1 h2) h3``\ として解釈されるように、演算子は左側に配置されるという規則が採用されている。一方、含意は右側に配置されるため、式\ ``A → B → C``\ は\ ``A → (B → C)``\ として解釈される。これは少し奇妙に思えるかもしれないが、複数の仮説を必要とする含意を表現するのに便利な方法だ。なぜなら、式\ ``A → B → C → D → E``\ は\ ``E``\ が\ ``A``\ 、\ ``B``\ 、\ ``C``\ 、\ ``D``\ から導かれることを意味するからだ。したがって、上記の例は次のように書くことができる：

.. code-block:: lean

    section
    variable (A B C D : Prop)

    -- BEGIN
    variable (h1 : A → (B → C))
    variable (h2 : D → A)
    variable (h3 : D)
    variable (h4 : B)

    #check h2 h3
    #check h1 (h2 h3)
    #check h1 (h2 h3) h4
    -- END

    end

また、式\ ``h1 (h2 h3)``\ では依然として括弧が必要であることに注意してください。

含意導入規則はやや厄介な規則であり、仮説を無効にしてしまう可能性がある。リーン表現の観点から見ると、この規則は次のように解釈できる。\ ``A``\ および\ ``B``\ が型\ ``Prop``\ を持ち、\ ``hA``\ が前提として\ ``A``\ が成り立つ場合、\ ``hB``\ は\ ``B``\ を証明するものであり、\ ``hA``\ が関与する可能性もある。このとき、表現\ ``fun h : A ↦ hB``\ は\ ``A → B``\ を証明するものとなる。\ ``↦``\ の記号としては\ ``\mapsto``\ を使用することができる。例えば、\ ``A → A ∧ A``\ を証明するためには、次のように構築することができる。

.. code-block:: lean

    section
    variable (A : Prop)

    -- BEGIN
    #check (fun h : A ↦ And.intro h h)
    -- END

    end

``fun``\ は「\ ``h``\ と仮定する」と読むことができる。実際、\ ``fun``\ は「関数」という意味であり、\ ``A → B``\ の証明とは、\ ``A``\ の証明の型から\ ``B``\ の証明の型への関数なのである。

``A``\ を前提として宣言する必要もなく、\ ``variable (h : A)``\ も存在しない。式\ ``fun h : A ↦ hB``\ により、前提\ ``h``\ はその括弧内の式に限定され、その後括弧内で\ ``h``\ を参照することができる。前提\ ``h : A``\ が与えられていれば、式\ ``And.intro h h``\ は\ ``A ∧ A``\ の証明となり、したがって式\ ``fun h : A ↦ And.intro h h``\ も\ ``A → A ∧ A``\ の証明となる。この場合、式が明確であるため括弧を省略しても問題ない。

.. code-block:: lean

    section
    variable (A : Prop)

    -- BEGIN
    #check fun h : A ↦ And.intro h h
    -- END
    end

上述のように、前提\ ``A ∧ ¬ B``\ から\ ``¬ B ∧ A``\ を証明することができた。代わりに、以下のようにして\ ``A ∧ ¬ B → ¬ B ∧ A``\ の証明も得ることができる。

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    #check (fun h : A ∧ ¬ B ↦ And.intro (And.right h) (And.left h))
    -- END

    end

私たちが行ったのは、前提を局所的な\ ``fun``\ 式の中に移動させただけです。

（ちなみに、\ ``fun``\ コマンドはラムダ記号の別の表記方法に過ぎません。したがって、次のように書くこともできました。）

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    #check (λ h : A ∧ ¬ B ↦ And.intro (And.right h) (And.left h))
    -- END
    end

ラムダ記号については後ほどもっと詳しく学びます。）

その他のコマンド
----------------

新しいLeanコマンドである\ ``example``\ を紹介しましょう。このコマンドを使用すると、Leanに「定理を証明しようとしている」と伝えることになります。より一般的に言えば、与えられた型の式を記述しようとしていることを示します。その後に、実際の証明や式そのものを記述する必要があります。

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h : A ∧ ¬ B ↦
    And.intro (And.right h) (And.left h)
    -- END

    end

このコマンドが与えられると、Leanは\ ``:=``\ の後に続く式をチェックし、その式が正しい型を持っているかを確認します。正しい型であれば、その式を有効な証明として受け入れます。そうでなければ、エラーが発生します。

``example``\ コマンドは、その後に続く式の種類に関する情報を提供するため、他の情報を省略することができる場合もあります。例えば、仮定の種類を記述しなくてもよいのです。

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h ↦
    And.intro (And.right h) (And.left h)
    -- END

    end

Leanは、私たちが前提\ ``A ∧ ¬ B``\ を用いてある含意を証明しようとしていることを認識しているため、\ ``fun h ↦``\ を記述する際には、識別子\ ``h``\ が仮定\ ``A ∧ ¬ B``\ を指していると推論することができる。

``show``\ という言葉を使って、システムにさらに多くの情報を提供することもできる。もし\ ``A``\ が命題で\ ``h : A``\ がその証明であるならば、表現「\ ``show A from h``\ 」は\ ``h``\ 単独と同じ意味を持つが、\ ``h``\ が\ ``A``\ の証明であることを示唆している。Leanがこの表現をチェックする際には、その周囲の表現を解析する前に、\ ``h``\ が本当に\ ``A``\ の証明であることを確認する。したがって、私たちの例では、次のように書くこともできる。

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h : A ∧ ¬ B ↦
    show ¬ B ∧ A from And.intro (And.right h) (And.left h)
    -- END

    end

さらに、より小さな式である\ ``And.right h``\ や\ ``And.left h``\ についても、以下のように注釈を付けることができます。

.. code-block:: lean


    section
    variable (A B : Prop)

    -- BEGIN
    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h : A ∧ ¬ B ↦
    show ¬ B ∧ A from And.intro
      (show ¬ B from And.right h)
      (show A from And.left h)
    -- END

    end


上記の例では\ ``show``\ のコマンドは必要ありませんでしたが、この書式を使用するにはいくつか良い理由があります。第一に、おそらく最も重要な点として、人間が証明を読みやすくなるからです。第二に、証明を書きやすくなるという点もあります。証明の過程で間違いを犯しても、意図を明確に示しておけばLeanはどこで間違えたのかを容易に特定し、意味のあるエラーメッセージを提示してくれます。最後に、\ ``show``\ の項目で情報を明記することで、他の箇所ではその情報を省略することができる場合が多いのです。なぜならLeanはユーザーが示した意図からその情報を推測することができるからです。

表記方法にはバリエーションがある。変数や前提を事前に宣言する代わりに、それらを例文の「引数」として表記し、その後にコロンを付けることもできる。

.. code-block:: lean

    example (A B : Prop) : A ∧ ¬ B → ¬ B ∧ A :=
    fun h : A ∧ ¬ B ↦
    show ¬ B ∧ A from And.intro
      (show ¬ B from And.right h)
      (show A from And.left h)

Leanを使って証明を書く際に役立つもう2つのテクニックがあります。1つ目は\ ``sorry``\ の使用です。これはLeanにおいて「魔法のような手段」と呼ばれ、あらゆる証明を構築するのに役立ちます。これを「ズル」と呼ぶ人もいますが、実際には段階的に正当な証明を構築するのに役立ちます。もしLeanが\ ``sorry``\ を含む証明を受け入れるならば、これまでに書いた証明の部分はすでにLeanの正しさのチェックを通過しているということになります。残りすべきことは、各\ ``sorry``\ を実際の証明に置き換えるだけです。

.. code-block:: lean

    section
    variable (A B : Prop)

    -- BEGIN
    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h ↦ sorry

    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h ↦ And.intro sorry sorry

    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h ↦ And.intro (And.right h) sorry

    example : A ∧ ¬ B → ¬ B ∧ A :=
    fun h ↦ And.intro (And.right h) (And.left h)
    -- END

    end

二つ目の工夫は、アンダースコアで示す補完用の穴を使うことである。式の中にアンダースコアを書くと、Lean はその値を補おうとする。定理の証明を全自動で作るよう求めるのではなく、文脈から値を推論させている。証明を書く箇所にアンダースコアを置いても、通常 Lean は証明を補ってくれない。その代わり、何が足りないかを示すエラーが表示される。この機能を使うと、ゴールから逆にたどりながら、証明項を少しずつ組み立てられる。上の例で\ ``sorry``\ をそれぞれアンダースコア\ ``_``\ に置き換え、表示されるエラーを見てみよう。それぞれの箇所で何を補う必要があり、その時点でどの変数や仮定が使えるかが分かる。

もう1つのヒントです：\ ``variable``\ コマンドで導入された変数や前提の範囲を明確にしたい場合は、\ ``section``\ という言葉で始まり、\ ``end``\ という言葉で終わるブロックの中にそれらを入れてください。

自然演繹の証明を組み立てる
--------------------------

この節では、各自然演繹規則に対応する翻訳を示すことで、自然演繹法による証明を機械的に翻訳する方法について説明する。すでにいくつかの対応関係については見てきたが、完全性を期すためにここで再度すべてを繰り返す。

含意
~~~~

含意の導入は\ ``fun``\ を用いて実現され、含意の除去は適用として表記されることはすでに説明した。

.. code-block:: lean

    section
      variable (A B : Prop)

      example : A → B :=
      fun h : A ↦
      show B from sorry

      section
        variable (h1 : A → B) (h2 : A)

        example : B := h1 h2
      end
    end

新しく定義された2つの変数の範囲をさらに限定するためのセクションが存在する点に注意してください。

連言
~~~~

すでに見てきたように、and-introductionは\ ``And.intro``\ を用いて実装されており、除去規則は\ ``And.left``\ および\ ``And.right``\ である。

.. code-block:: lean

    section
      variable (h1 : A) (h2 : B)

      example : A ∧ B := And.intro h1 h2
    end

    section
      variable (h : A ∧ B)

      example : A := And.left h
      example : B := And.right h
    end

選言
~~~~

「or」接続子に関する規則は、\ ``Or.inl``\ および\ ``Or.inr``\ に記載されています。

.. code-block:: lean

    section
      variable (h : A)

      example : A ∨ B := Or.inl h
    end

    section
      variable (h : B)

      example : A ∨ B := Or.inr h
    end

除外規則は少し複雑です。\ ``A ∨ B``\ から\ ``C``\ を証明するためには、3つの論拠が必要です。すなわち、\ ``A ∨ B``\ の証明である\ ``h``\ 、\ ``A``\ から\ ``C``\ への証明、そして\ ``B``\ から\ ``C``\ への証明です。論証の構造を明確にするために改行やインデントを使い、以下のように書くことができます。

.. code-block:: lean

    section
    -- BEGIN
    variable (h : A ∨ B) (ha : A → C) (hb : B → C)
    example : C :=
    Or.elim h
      (fun h1 : A ↦
        show C from ha h1)
      (fun h1 : B ↦
        show C from hb h1)
    -- END
    end

注目すべきは、概念的にこれら2つのブランチが互いに排他的であるため、各ブランチ内でラベル\ ``h1``\ を再利用することができるという点です。

否定
~~~~

内部的には、否定\ ``¬ A``\ は\ ``A → False``\ によって定義されており、これは\ ``A``\ が不可能なことを意味していると考えることができる。したがって、否定の規則は含意の規則と類似している。\ ``¬ A``\ を証明するためには、\ ``A``\ を仮定して矛盾を導き出す必要がある。

.. code-block:: lean

    example : ¬ A :=
    fun h : A ↦
    show False from sorry

もし\ ``¬ A``\ の否定を証明したならば、それを\ ``A``\ の証明に適用することで矛盾を導き出すことができる。

.. code-block:: lean

    section
    -- BEGIN
    variable (h1 : ¬ A) (h2 : A)

    example : False := h1 h2
    -- END

    end

真と偽
~~~~~~

*ex falso*\ のルールは\ ``False.elim``\ と呼ばれています。

.. code-block:: lean

    section
    -- BEGIN
    variable (h : False)

    example : A := False.elim h
    -- END
    end

``True``\ については、明らかに真であるという事実以外、特に言うことはあまりない。

.. code-block:: lean

    example : True := trivial

双条件
~~~~~~

「必要十分条件」とは、\ ``Iff.intro``\ に記載されている導入規則によるものである。

.. code-block:: lean

    example : A ↔ B :=
    Iff.intro
      (fun h : A ↦
        show B from sorry)
      (fun h : B ↦
        show A from sorry)

いつものように、構造を明確にするためにインデントを使用しています。\ ``h``\ という同じラベルが両方のブランチで使用されていることに注目してくださいが、それぞれで異なる意味を持っています。なぜなら、\ ``fun``\ の作用範囲は、それが現れている式に限定されるからです。

排除規則としては、「モドス・ポネンス」および「モドス・ポネンス（逆順）」について\ ``Iff.mp``\ および\ ``Iff.mpr``\ が適用される。

.. code-block:: lean

    section
      variable (h1 : A ↔ B)
      variable (h2 : A)

      example : B := Iff.mp h1 h2
    end

    section
      variable (h1 : A ↔ B)
      variable (h2 : B)

      example : A := Iff.mpr h1 h2
    end

背理法
~~~~~~

最後に、背理法についての規則がある。これについては\ :numref:`第%s章 <classical_reasoning>`\ でより詳しく説明するが、ここでは完全性を期すために記載している。

このルールは\ ``byContradiction``\ と呼ばれています。このルールには1つの引数があり、それは\ ``¬ A``\ から\ ``False``\ を証明するものです。このルールを使用するには、\ ``open Classical``\ と記述することでLeanに古典的推論を許可するよう求めなければなりません。これはファイルの冒頭で行っても、ルールを使用する前のいつでも行うことができます。あるセクション内で\ ``open Classical``\ と記述した場合、そのセクション内ではその効力が持続します。

.. code-block:: lean

    section
      open Classical

      example : A :=
      byContradiction
        (fun h : ¬ A ↦
          show False from sorry)
    end

例
~~~

前章では、\ :math:`A \to B`\ および\ :math:`B \to C`\ から\ :math:`A \to C`\ を証明するための以下の論証を構築した：

.. raw:: html

   <img src="_static/propositional_logic_in_lean.3.png">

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

これをリーンの観点からモデル化すると、次のようになる。

.. code-block:: lean

    section
    variable (A B C : Prop)

    -- BEGIN
    variable (h1 : A → B)
    variable (h2 : B → C)

    example : A → C :=
    fun h : A ↦
    show C from h2 (h1 h)
    -- END

    end

自然演繹による証明において、取り消されない仮説は、Leanバージョンでは変数として宣言されることに注意してください。

また、以下の証明も構築した：

.. raw:: html

   <img src="_static/propositional_logic_in_lean.4.png">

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
   \UIM{(A \to (B \to C)) \to (A \wedge B \to C)}
   \DP
   \end{center}

リーンでの表記方法は以下の通りです。

.. code-block:: lean

    example (A B C : Prop) : (A → (B → C)) → (A ∧ B → C) :=
      fun h1 : A → (B → C) ↦
      fun h2 : A ∧ B ↦
      show C from h1 (And.left h2) (And.right h2)

これが成り立つのは、\ ``And.left h2``\ が\ ``A``\ の証明であり、\ ``And.right h2``\ が\ ``B``\ の証明であるからです。

最後に、\ :math:`A \wedge (B \vee C) \to (A \wedge B) \vee (A \wedge C)`\ に対する以下の証明を構築した：

.. raw:: html

   <img src="_static/propositional_logic_in_lean.5.png">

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
   \UIM{(A \wedge (B \vee C)) \to ((A \wedge B) \vee
     (A \wedge C))}
   \DP
   \end{center}

レンの観点から見たバージョンは以下の通りです。

.. code-block:: lean

    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) :=
    fun h1 : A ∧ (B ∨ C) ↦
    Or.elim (And.right h1)
      (fun h2 : B ↦
        show (A ∧ B) ∨ (A ∧ C) from Or.inl (And.intro (And.left h1) h2))
      (fun h2 : C ↦
        show (A ∧ B) ∨ (A ∧ C) from Or.inr (And.intro (And.left h1) h2))

実際、\ ``fun``\ が\ ``λ``\ という記号の別表現であり、Leanが多くの場合仮定の型を自動的に推論できることを考えると、この証明を非常に簡潔に書くことができる。

.. code-block:: lean

    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) :=
    λ h1 ↦ Or.elim (And.right h1)
      (λ h2 ↦ Or.inl (And.intro (And.left h1) h2))
      (λ h2 ↦ Or.inr (And.intro (And.left h1) h2))

しかし、その証明方法は非常に難解である。このような書き方を採用すると、証明の記述が困難になり、読みにくく、理解しにくく、メンテナンスやデバッグも困難になる。戦術的なアプローチは、こうした問題をある程度軽減する手段の一つである。

タクティクモード
----------------

これまで、Leanにおける証明の記述方法としては「項モード」のみを説明してきました。項モードでは、証明を直接構文表現として記述することができます。このセクションでは、「タクティクモード」について紹介します。タクティクモードでは、タクティクという指示に従って証明を構築することができ、よりインタラクティブな方法で証明を記述することが可能になります。ある時点で証明すべき命題を「目標」と呼び、戦略とはその目標を証明しやすい形に変換するための指示です。タクティクモードで証明が完了すれば、Leanはその指示に従ってそれを証明項に変換することができるはずです。

戦略は非常に強力な道具であり、面倒な作業の多くを肩代わりしてくれ、証明をはるかに短く書くことを可能にしてくれる。これらの戦略については、進めながら徐々に紹介していくつもりだ。

``:=``\ の後にキーワード\ ``by``\ を入力することで、タクティクモードに入ることができます。

.. code-block:: lean

    -- term mode
    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) :=
    fun h1 : A ∧ (B ∨ C) ↦
    Or.elim (And.right h1)
      (fun h2 : B ↦
        show (A ∧ B) ∨ (A ∧ C) from Or.inl (And.intro (And.left h1) h2))
      (fun h2 : C ↦
        show (A ∧ B) ∨ (A ∧ C)
          from Or.inr (And.intro (And.left h1) h2))

    -- tactic mode
    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) := by
      intro (h1 : A ∧ (B ∨ C))
      cases h1 with
      | intro h1 h2 => cases h2 with
        | inl h2 =>
          apply Or.inl
          apply And.intro
          exact h1
          exact h2
        | inr h2 =>
          apply Or.inr
          apply And.intro
          exact h1
          exact h2

``fun h1 ↦ h2``\ の代わりに\ ``intro (h1 : A ∧ (B ∨ C))``\ を使用することで、仮定\ ``h1``\ を「導入」し、その後\ ``h2``\ に関する指示を出します。

``Or.elim h``\ や\ ``And.elim h``\ の代わりに\ ``cases h with``\ を使用し、\ ``h``\ の証明がなされた可能性のあるケースを\ ``|``\ で列挙した上で、各ケースについて証明を続ける。連言の場合、\ ``h``\ が成立するには\ ``And.intro h1 h2``\ による方法しかない（Leanでは\ ``intro h1 h2``\ のみが許可されている）。選言の場合には2つのケースがあり、\ ``h``\ は\ ``Or.inl h1``\ または\ ``Or.inr h2``\ のいずれかである可能性がある（これも\ ``inl h1``\ および\ ``inr h2``\ として記述する必要がある）。

例えば、\ ``Or.inl``\ 、\ ``Or.inr``\ 、\ ``And.intro``\ の各引数をすべて一度に指定する代わりに、\ ``apply Or.inl``\ として記述し、後で欠けている部分を補うこともできる。実際、Leanでは\ ``Or.inl : A → A ∨ B``\ は条件付き命題の証明と見なされ、\ ``h : A → B``\ が与えられれば\ ``apply h``\ によって目標は\ ``B``\ から\ ``A``\ に変わる。これは「\ ``A``\ が\ ``B``\ を意味するので、\ ``B``\ を証明するためには\ ``A``\ を証明すれば十分だ」ということだ。最後に、目標が\ ``A``\ や\ ``h1 : A``\ の場合は、\ ``exact h1``\ と記述することでその目標を達成したことになる。

私たちは、自分たちのニーズに合わせて戦術や用語を組み合わせていくつもりだ。この教科書を通じて、徐々により多くの戦術を紹介していく。

タクティクモードの証明ではインデントや改行が重要である。一方、項モードの証明では空白の扱いは影響しないため、すべての項モードの証明を1行に書くことも可能だ。どちらのモードにおいても、証明の構造を明確にし、読みやすくするためのインデントや改行の規則を採用する。


前向き推論
----------

Lean では、項モードの式としてもタクティクとしても使える\ ``have``\ を用いて、前向き推論による証明を書ける。\ ``show``\ もタクティクとして使える。

.. code-block:: lean

    section
    variable (A B C : Prop)

    -- BEGIN
    variable (h1 : A → B)
    variable (h2 : B → C)

    -- term mode
    example : A → C :=
      fun h : A ↦
      have h3 : B := h1 h
      show C from h2 h3

    -- tactic mode
    example : A → C := by
      intro (h : A)
      have h3 : B := h1 h
      show C
      exact h2 h3
    -- END

    end

行\ ``have h : A := expr``\ では、\ ``A``\ の（長くなる可能性のある）証明式\ ``expr``\ に\ ``h``\ という名前が付けられている。証明の残りの部分では、証明式\ ``expr``\ そのものまたはその名前\ ``h``\ を互いに置き換えて使用しても、完全に同じ意味になる。したがって、前述の証明の最後の行は\ ``exact h2 (h1 h)``\ を省略したものと考えることができる。なぜなら\ ``h3``\ が\ ``h1 h``\ を省略しているからだ。このような省略は、特に証明式\ ``expr``\ が長く、何度も繰り返し使用される場合には、大きな効果をもたらすことがある。

``have``\ を使用することには多くの利点がある。まず第一に、証明をより読みやすくする。上述の例では、\ ``B``\ が補助的な目標として明示的に示されている。また、同じ内容を繰り返し記述する必要もなくなる。\ ``h3``\ が一度導入されれば、その後何度も繰り返し使用でき、証明を重複させることなく進めることができる。さらに、証明の構築やデバッグも容易になる。\ ``B``\ を補助的な目標として明示することで、その目標が適切に達成されなかった場合に、Leanがより詳細なエラーメッセージを表示してくれるのだ。

``have``\ および\ ``exact``\ については、式\ ``h1 h``\ が\ ``B``\ の項モードによる証明であり、\ ``h2 h3``\ が\ ``C``\ の項モードによる証明であるため、これらは項モードとタクティクモードが混在している例です。\ ``exact``\ においては、これこそがタクティクモードの本来の目的です。\ ``have``\ については、\ ``have h3 : B := by ...``\ を記述することでタクティクモードに戻し、補助的な目標を証明することができます。

以前に、私たちは以下のような主張について考察したことがある。これを部分的に「タクティクモード」に翻訳すると次のようになる：

.. code-block:: lean

    example (A B C : Prop) : (A → (B → C)) → (A ∧ B → C) :=
      fun h1 : A → (B → C) ↦
      fun h2 : A ∧ B ↦
      show C from h1 (And.left h2) (And.right h2)

    example (A B C : Prop) : (A → (B → C)) → (A ∧ B → C) := by
      intro (h1 : A → (B → C)) (h2 : A ∧ B)
      exact h1 (And.left h2) (And.right h2)

``intro``\ を使用すると、一度に複数の仮定を設定することができる。\ ``have``\ を使用すると、より明確に表現することができる。

.. code-block:: lean

    example (A B C : Prop) : (A → (B → C)) → (A ∧ B → C) := by
      intro (h1 : A → (B → C)) (h2 : A ∧ B)
      have h3 : A := And.left h2
      have h4 : B := And.right h2
      exact h1 h3 h4

もっと詳しく書くこともできる。もう一行追加してもいいだろう。

.. code-block:: lean

    example (A B C : Prop) : (A → (B → C)) → (A ∧ B → C) := by
      intro (h1 : A → (B → C)) (h2 : A ∧ B)
      have h3 : A := And.left h2
      have h4 : B := And.right h2
      have h5 : B → C := h1 h3
      show C
      exact h5 h4

情報を追加しても、必ずしも証明が読みやすくなるわけではありません。個々の式が簡単で理解しやすい場合、詳細に記述することで逆に読みにくくなることもあります。Leanを使いこなすにつれて、自分なりのスタイルを身につけ、どのステップを詳しく記述するかを自分の判断で決めるようになるでしょう。

以下は、\ ``have``\ を用いて展開した場合の、いくつかの基本的な推論の例です。論理積の導入規則においては、まず各項を個別に示し、その後それらを組み合わせるという手順になります。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A := by
      intro (h1 : A ∧ B)
      have h2 : A := And.left h1
      have h3 : B := And.right h1
      show B ∧ A
      exact And.intro h3 h2

このバージョンと比較してみましょう。このバージョンではまず「\ ``And.intro``\ のルールを使用する」と明記され、その後2つの結果となる目標が具体的に示されています。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A := by
      intro (h1 : A ∧ B)
      apply And.intro
      . show B
        exact And.right h1
      . show A
        exact And.left h1

残りの2つの目標を区切るために\ ``.``\ が使用されている点に注意してください。この区切りはインデントによって影響を受けます。

改めて申し上げますが、問題となっているのは読みやすさだけです。以下の短期モード版を使用しても、Leanは問題なく動作します。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A :=
    λ h ↦ And.intro (And.right h) (And.left h)

「または」演繹規則を使用する際には、関連する選言を明示的に述べる方が、理解しやすい場合が多い。

.. code-block:: lean

    example (A B C : Prop) : C := by
    have h : A ∨ B := sorry
    show C
    apply Or.elim h
    . intro (hA : A)
      sorry
    . intro (hB : B)
      sorry

以下は、前節の例を\ ``have``\ 構造で示したものです：

.. code-block:: lean

    -- tactic mode
    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) := by
    intro (h1 : A ∧ (B ∨ C))
    have h2 : A := And.left h1
    have h3 : B ∨ C := And.right h1
    show (A ∧ B) ∨ (A ∧ C)
    apply Or.elim h3
    . intro (h4 : B)
      have h5 : A ∧ B := And.intro h2 h4
      show (A ∧ B) ∨ (A ∧ C)
      exact Or.inl h5
    . intro (h4 : C)
      have h5 : A ∧ C := And.intro h2 h4
      show (A ∧ B) ∨ (A ∧ C)
      exact Or.inr h5

    -- term mode
    example (A B C : Prop) : A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) :=
    fun h1 : A ∧ (B ∨ C) ↦
    have h2 : A := And.left h1
    have h3 : B ∨ C := And.right h1
    show (A ∧ B) ∨ (A ∧ C) from
      Or.elim h3
        (fun h4 : B ↦
          have h5 : A ∧ B := And.intro h2 h4
          show (A ∧ B) ∨ (A ∧ C) from Or.inl h5)
        (fun h4 : C ↦
          have h5 : A ∧ C := And.intro h2 h4
          show (A ∧ B) ∨ (A ∧ C) from Or.inr h5)


.. _definitions_and_theorems:

定義と定理
----------

リーンアプローチによって、後で使うために定義や定理に名前を付けることができる。例えば、ここに新しい「接続子」の定義がある：

.. code-block:: lean

    def triple_and (A B C : Prop) : Prop :=
    A ∧ (B ∧ C)

``example``\ コマンドと同様に、引数\ ``A``\ 、\ ``B``\ 、\ ``C``\ を\ ``variable``\ コマンドで事前に宣言するか、定義自体の中で宣言するかは問題ありません。このように定義したものを、どのような式にも適用することができます。

.. code-block:: lean

    def triple_and (A B C : Prop) : Prop :=
    A ∧ (B ∧ C)

    section
    -- BEGIN
    variable (D E F G : Prop)

    #check triple_and (D ∨ E) (¬ F → G) (¬ D)
    -- END
    end

後ほど、自然数から自然数への関数のような、より興味深い定義例をいくつか見ていきます。この関数は、入力値を2倍にするものです。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    def double (n : ℕ) : ℕ := n + n

さらに興味深いのは、Leanを使えば定理に名前を付け、後で推論規則として利用することもできるという点です。例えば、以下の定理を考えてみましょう。

.. code-block:: lean

    theorem and_commute (A B : Prop) : A ∧ B → B ∧ A :=
    fun h ↦ And.intro (And.right h) (And.left h)

一度定義してしまえば、自由に使うことができるのだ。

.. code-block:: lean

    theorem and_commute (A B : Prop) : A ∧ B → B ∧ A :=
    fun h ↦ And.intro (And.right h) (And.left h)

    section
    -- BEGIN
    variable (C D E : Prop)
    variable (h1 : C ∧ ¬ D)
    variable (h2 : ¬ D ∧ C → E)

    example : E := h2 (and_commute C (¬ D) h1)
    --END

    end

この例では、\ ``h1``\ に含まれているはずの引数\ ``C``\ と\ ``¬ D``\ を明示的に指定しなければならないのが面倒です。実際には、\ ``and_commute``\ の定義の中でLeanにこれを指示することが可能なのです。

.. code-block:: lean

    theorem and_commute {A B : Prop} : A ∧ B → B ∧ A :=
    fun h ↦ And.intro (And.right h) (And.left h)

ここでは、波線で囲まれた括弧が、引数\ ``A``\ および\ ``B``\ が\ *暗黙的*\ であることを示しています。つまり、定理が使用される際にLeanが文脈からこれらの引数を自動的に推測すべきだということです。そのため、以下のように書くことができます。

.. code-block:: lean

    theorem and_commute {A B : Prop} : A ∧ B → B ∧ A :=
    fun h ↦ And.intro (And.right h) (And.left h)

    section
    -- BEGIN
    variable (C D E : Prop)
    variable (h1 : C ∧ ¬ D)
    variable (h2 : ¬ D ∧ C → E)

    example : E := h2 (and_commute h1)
    -- END

    end

実際、Leanのライブラリには、まさにこのような方法で定義された定理\ ``and_comm``\ が存在する。

これら2つの定義によっても同じ結果が得られる。

定義や定理は数学において非常に重要であり、基本的な原理から複雑な理論を構築するための基盤となります。Leanでは、\ ``theorem``\ の代わりに\ ``lemma``\ という表記も認められています。

興味深いことに、インタラクティブな定理証明においては、私たちがよく知っている推論パターンさえも定義することができる。例えば、以下に挙げたすべての推論は、前章で取り上げられたものだ。

.. code-block:: lean

    namespace hidden

    variable {A B : Prop}

    theorem Or_resolve_left (h1 : A ∨ B) (h2 : ¬ A) : B :=
    Or.elim h1
      (fun h3 : A ↦ show B from False.elim (h2 h3))
      (fun h3 : B ↦ show B from h3)

    theorem Or_resolve_right (h1 : A ∨ B) (h2 : ¬ B) : A :=
    Or.elim h1
      (fun h3 : A ↦ show A from h3)
      (fun h3 : B ↦ show A from False.elim (h2 h3))

    theorem absurd (h1 : ¬ A) (h2 : A) : B :=
    False.elim (h1 h2)

    end hidden

実際、Leanのライブラリでは\ ``Or.resolve_left``\ 、\ ``Or.resolve_right``\ 、\ ``absurd``\ が定義されています。エラーが発生するのを避けるために、\ ``namespace``\ コマンドを使用して名前の衝突を防ぎました。

Leanにおいて命題論理から基本的な事実を証明するよう求められる場合、命題論理と同様に、私たちの目的はLeanの基本機能の使い方を学んでもらうことです。そのため、そのような演習ではライブラリにある事実を使用してはいけません。しかし、本格的な数学へと進むにつれては、ライブラリの事実をより自由に使用しても構いません。

その他の構文
------------

このセクションでは、上級ユーザー向けに、Leanに備わっているいくつかの追加的な構文機能について説明します。これらの構文機能は多くの場合非常に便利であり、証明をより見栄えよく見せることもできます。

例えば、バックスラッシュを付けた下付き数字を使用することもできます。\ ``h\1``\ と入力することで\ ``h₁``\ を表現できます。これらのラベルはLeanにとっては関係ないため、違いは見た目上のものだけです。

もう一つの特徴として、\ ``fun``\ および\ ``intro``\ ではラベルを省略することができ、これにより「匿名の仮定」が設定される。タクティクモードでは、戦術\ ``assumption``\ を使用してこの匿名の仮定を利用することができる。

.. code-block:: lean

    example : A → A ∨ B := by
      intro
      show A ∨ B
      apply Or.inl
      assumption

テキストモードでは、\ ``\f<``\ および\ ``\f>``\ と入力することで、フランス語の引用符で命題名を囲むことで、その匿名の仮定を呼び出すことができる。

.. code-block:: lean

    example : A → A ∨ B :=
    fun _ ↦ Or.inl ‹A›

ラベルを付けずに\ ``have``\ という単語を使用することもでき、同じ規則に従ってそれらを参照することができます。以下に、これらの機能を利用した例を示します。

.. code-block:: lean

    theorem my_theorem {A B C : Prop} :
        A ∧ (B ∨ C) → (A ∧ B) ∨ (A ∧ C) := by
      intro (h : A ∧ (B ∨ C))
      have : A := And.left h
      have : (B ∨ C) := And.right h
      show (A ∧ B) ∨ (A ∧ C)
      apply Or.elim ‹B ∨ C›
      . intro
        have : A ∧ B := And.intro ‹A› ‹B›
        show (A ∧ B) ∨ (A ∧ C)
        apply Or.inl
        assumption
      . intro
        have : A ∧ C := And.intro ‹A› ‹C›
        show (A ∧ B) ∨ (A ∧ C)
        apply Or.inr
        assumption

別のコツとしては、\ ``h``\ が連言である場合には\ ``And.left h``\ と\ ``And.right h``\ の代わりに\ ``h.left``\ と\ ``h.right``\ を使うことができ、Leanがあなたが証明しようとしているのが連言であると判断した場合には、\ ``And.intro h1 h2``\ の代わりに\ ``\<``\ と\ ``\>``\ を使って\ ``⟨h1, h2⟩``\ を表記することができる（フランス語の引用符との違いに注意してください）。このような規則を使えば、以下のように記述することができる。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A :=
    fun h : A ∧ B ↦
    show B ∧ A from ⟨h.right, h.left⟩

これは、以下の表現を略したものに過ぎない。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A :=
    fun h : A ∧ B ↦
    show B ∧ A from And.intro (And.right h) (And.left h)

さらに簡潔に言えば、次のように書くこともできる：

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A :=
    fun h ↦ ⟨h.right, h.left⟩

``fun``\ を使えば、連言詞を分解することも可能で、このように使うことができます。

.. code-block:: lean

    example (A B : Prop) : A ∧ B → B ∧ A :=
    fun ⟨h₁, h₂⟩ ↦ ⟨h₂, h₁⟩

同様に、もし\ ``h``\ が双条件ならば、\ ``Iff.mp h``\ と\ ``Iff.mpr h``\ の代わりに\ ``h.mp``\ と\ ``h.mpr``\ を、\ ``Iff.intro h1 h2``\ の代わりに\ ``⟨h1, h2⟩``\ を使ってもよい。その結果、Leanはこれらの証明を正しく理解することができる。

.. code-block:: lean

    example (A B : Prop) : B ∧ (A ↔ B) → A :=
    fun ⟨hB, hAB⟩ ↦
    hAB.mpr hB

    example (A B : Prop) : A ∧ B ↔ B ∧ A :=
    ⟨fun ⟨h₁, h₂⟩ ↦ ⟨h₂, h₁⟩, fun ⟨h₁, h₂⟩ ↦ ⟨h₂, h₁⟩⟩

最後に、証明にコメントを追加するには2つの方法があります。1つ目は、ダブルダッシュ\ ``--``\ の後から行の終わりまでのテキストはLeanプロセッサによって無視されます。2つ目は、\ ``/-``\ と\ ``-/``\ の間にあるテキストはブロックコメントを示し、これも同様に無視されます。ブロックコメントは入れ子にすることも可能です。

.. code-block:: lean

    /- This is a block comment.
       It can fill multiple lines. -/

    example (A : Prop) : A → A :=
    fun a : A ↦      -- assume the antecedent
    show A from a     -- use it to establish the conclusion

演習問題
--------

項モードとタクティクモードの両方で証明しなさい。

.. code-block:: lean

    section
    variable (A B C D : Prop)

    -- BEGIN
    example : A ∧ (A → B) → B :=
    sorry

    example : A → ¬ (¬ A ∧ B) :=
    sorry

    example : ¬ (A ∧ B) → (A → ¬ B) :=
    sorry

    example (h₁ : A ∨ B) (h₂ : A → C) (h₃ : B → D) : C ∨ D :=
    sorry

    example (h : ¬ A ∧ ¬ B) : ¬ (A ∨ B) :=
    sorry

    example : ¬ (A ↔ ¬ A) :=
    sorry
    -- END

    end
