.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

.. _first_order_logic_in_lean:


Lean における一階述語論理
=========================

関数、述語、関係
----------------

前章では、一階述語論理の言語について説明しました。本書を通じて、Leanに組み込まれている論理がはるかに表現力に富んでいることがわかるでしょう。しかし、Leanには一階述語論理が含まれているのです。つまり、一階述語論理で表現でき（証明できる）ものであれば、Leanでも同様に表現でき（証明できる）ということです。

Leanは、「型理論」と呼ばれる基礎的な枠組みに基づいている。この枠組みでは、すべての変数が何らかの「型」の要素を取るものと仮定される。一階述語論理の観点から言えば、型とは「論理的な世界」や「論述の領域」と考えることができる。

例えば、1つの定数記号、1つの一項関数記号、1つの二項関数記号、1つの一項関係記号、1つの二項関係記号を持つ一階言語を扱いたいとする。この場合、「全体集合」を表す新しい型\ ``U``\ を定義し、関連する記号を以下のように宣言することができる。

.. code-block:: lean

    axiom U : Type

    axiom c : U
    axiom f : U → U
    axiom g : U → U → U
    axiom P : U → Prop
    axiom R : U → U → Prop

それらを以下のように使用することができる。

.. code-block:: lean


    axiom U : Type

    axiom c : U
    axiom f : U → U
    axiom g : U → U → U
    axiom P : U → Prop
    axiom R : U → U → Prop

    -- BEGIN
    variable (x y : U)

    #check c
    #check f c
    #check g x y
    #check g x (f c)

    #check P (g x (f c))
    #check R x y
    -- END

``#check``\ コマンドによると、最初の4つの式は\ ``U``\ 型であり、最後の2つの式は\ ``Prop``\ 型である。大まかに言えば、最初の4つの式は一階述語論理の項に対応し、最後の2つの式は公式に対応している。

以下のすべてに注意してください：

-  一項関数は\ ``U → U``\ 型のオブジェクトとして表現され、二項関数は\ ``U → U → U``\ 型のオブジェクトとして表現される。これらの表記方法は、命題間の含意関係を表す際に使用されるものと同じである。
-  例えば、\ ``f``\ を\ ``x``\ に適用した結果を表すために\ ``f x``\ と書き、\ ``g``\ を\ ``x``\ および\ ``y``\ に適用した結果を表すために\ ``g x y``\ と書く。これは、一階述語論理においてモドゥス・ポネンスを用いたときと同じ方法だ。式\ ``g x (f c)``\ では、\ ``f c``\ が単一の引数として解釈されるようにするために括弧が必要である。
-  一項述語は\ ``U → Prop``\ 型のオブジェクトとして表現され、二項述語は\ ``U → U → Prop``\ 型のオブジェクトとして表現される。二項関係\ ``R``\ は、論理空間\ ``U``\ 内の2つの引数を取り、命題を返す関数と考えることができる。
-  ``P x``\ という表記は、\ ``P``\ が\ ``x``\ について成り立つという主張を示し、\ ``R x y``\ という表記は、\ ``R``\ が\ ``x``\ および\ ``y``\ について成り立つという主張を示す。

``axiom``\ と\ ``variable``\ の間に、Leanにおいてどのような違いがあるのか疑問に思うかもしれません。以下のような記述も有効です。

.. code-block:: lean

    variable (U : Type)

    variable (c : U)
    variable (f : U → U)
    variable (g : U → U → U)
    variable (P : U → Prop)
    variable (R : U → U → Prop)

    variable (x y : U)

    #check c
    #check f c
    #check g x y
    #check g x (f c)

    #check P (g x (f c))
    #check R x y

例はほぼ同じように動作しますが、\ ``axiom``\ コマンドと\ ``variable``\ コマンドは全く異なる機能を果たします。\ ``constant``\ コマンドは、新しいオブジェクトを宣言し、それをLeanが認識しているオブジェクトのリストに追加します。一方、\ ``variable``\ コマンドは初回実行時には何も作成しません。代わりに、対応する識別子を使用して式を入力するたびに、Leanが対応する型の一時変数を作成するよう指示します。

多くの型は、Leanの標準ライブラリ内で既に定義されている。例えば、\ ``Nat``\ という表記で自然数を表す型が存在する。この型に対しては、\ ``ℕ``\ という表記も使用できる。

.. code-block:: lean

    #check Nat

    notation:1 "ℕ" => Nat

    #check ℕ

Unicodeの\ ``ℕ``\ は、\ ``\nat``\ または\ ``\N``\ を使って入力することができます。これら2つの表現は同じ意味を持ちます。

この組み込み型を利用することで、前章で説明したように、算術における言語を次のようにモデル化することができる。

.. code-block:: lean

    -- BEGIN
    namespace hidden
    notation:1 "ℕ" => Nat

    axiom mul : ℕ → ℕ → ℕ
    axiom add : ℕ → ℕ → ℕ
    axiom square : ℕ → ℕ
    axiom even : ℕ → Prop
    axiom odd : ℕ → Prop
    axiom prime : ℕ → Prop
    axiom divides : ℕ → ℕ → Prop
    axiom lt : ℕ → ℕ → Prop
    axiom zero : ℕ
    axiom one : ℕ

    end hidden
    -- END

``namespace``\ コマンドを使用することで、Leanライブラリ内で既に定義されている識別子との衝突を避けることができた。（名前空間の外では、先ほど定義した定数\ ``mul``\ は\ ``hidden.mul``\ という名前で扱われる。）再度\ ``#check``\ コマンドを使ってこれらを試してみることもできる。

.. code-block:: lean

    namespace hidden
    notation:1 "ℕ" => Nat

    axiom mul : ℕ → ℕ → ℕ
    axiom add : ℕ → ℕ → ℕ
    axiom square : ℕ → ℕ
    axiom even : ℕ → Prop
    axiom odd : ℕ → Prop
    axiom prime : ℕ → Prop
    axiom divides : ℕ → ℕ → Prop
    axiom lt : ℕ → ℕ → Prop
    axiom zero : ℕ
    axiom one : ℕ
    end hidden

    -- BEGIN
    namespace hidden

    variable (w x y z : ℕ)

    #check mul x y
    #check add x y
    #check square x
    #check even x

    end hidden
    -- END

二進数演算や関係における中置表記を宣言することも可能だ。

.. code-block:: lean

    namespace hidden
    notation:1 "ℕ" => Nat

    axiom mul : ℕ → ℕ → ℕ
    axiom add : ℕ → ℕ → ℕ
    axiom square : ℕ → ℕ
    axiom even : ℕ → Prop
    axiom odd : ℕ → Prop
    axiom prime : ℕ → Prop
    axiom divides : ℕ → ℕ → Prop
    axiom lt : ℕ → ℕ → Prop
    axiom zero : ℕ
    axiom one : ℕ

    variable (w x y z : ℕ)

    #check mul x y
    #check add x y
    #check square x
    #check even x

    -- BEGIN
    local infix:65   " + " => add
    local infix:70   " * " => mul
    local infix:50   " < " => lt
    -- END

    end hidden

（数字\ ``1``\ 、\ ``2``\ 、\ ``3``\ ……の表記方法を決めるのは少し面倒です。）   以上の準備が整えば、上記の例は次のように表現できます。

.. code-block:: lean

    namespace hidden
    notation:1 "ℕ" => Nat

    axiom mul : ℕ → ℕ → ℕ
    axiom add : ℕ → ℕ → ℕ
    axiom square : ℕ → ℕ
    axiom even : ℕ → Prop
    axiom odd : ℕ → Prop
    axiom prime : ℕ → Prop
    axiom divides : ℕ → ℕ → Prop
    axiom lt : ℕ → ℕ → Prop
    axiom zero : ℕ
    axiom one : ℕ

    variable (w x y z : ℕ)

    #check mul x y
    #check add x y
    #check square x
    #check even x

    local infix:65   " + " => add
    local infix:70   " * " => mul
    local infix:50   " < " => lt

    -- BEGIN
    #check even (x + y + z) ∧ prime ((x + one) * y * y)
    #check ¬ (square (x + y * z) = w) ∨ x + y < z
    #check x < y ∧ even x ∧ even y → x + one < y
    -- END

    end hidden

実際、「square」関数を除いて、ここで説明されているすべての関数、述語、関係式はLeanライブラリ内で定義されています。ファイルの冒頭で\ ``import Mathlib.Data.Nat.Prime``\ モジュールをインポートすることで、これらの関数や述語を利用することができるようになります。

.. code-block:: lean

    import Mathlib.Data.Nat.Prime

    axiom square : ℕ → ℕ

    variable (w x y z : ℕ)

    #check Even (x + y + z) ∧ Prime ((x + 1) * y * y)
    #check ¬ (square (x + y * z) = w) ∨ x + y < z
    #check x < y ∧ Even x ∧ Even y → x + 1 < y

ここでは、定数\ ``square``\ を公理的に定義していますが、その他の演算や述語についてはLeanライブラリを参照しています。本書では、演習問題でどのライブラリの事実を使用すべきかを明確に示す方法で進めていくことが多いです。

改めて、構文における以下の点に注意してください。

-  通常の数学記法とは異なり、Leanでは関数は括弧やコンマなしで適用されます。例えば、\ :math:`\mathit{square}(x)`\ や\ :math:`\mathit{add}(x, y)`\ の代わりに\ ``square x``\ や\ ``add x y``\ と書きます。
-  述語や関係についても同様である。記号論理で行われるように、\ :math:`\mathit{even}(x)`\ や\ :math:`\mathit{lt}(x, y)`\ の代わりに\ ``even x``\ や\ ``lt x y``\ と表記するのである。
-  表記\ ``add : ℕ → ℕ → ℕ``\ は、加算演算が2つの引数を取り、その両方が自然数である場合に適用され、結果として自然数が返されることを示しています。
-  同様に、記号\ ``divides : ℕ → ℕ → Prop``\ は\ ``divides``\ が二項関係であることを示しており、この二項関係は2つの自然数を引数として取り、命題を形成する。言い換えれば、\ ``divides x y``\ は\ ``x``\ が\ ``y``\ を割り切るという主張を表している。

Leanを使えば、項と式を区別するのに役立ちます。Lean内で\ ``x + y + 1``\ という式を\ ``#check``\ すると、その式の型が\ ``ℕ``\ であると示されます。つまり、それは自然数を表しているということです。一方、\ ``even (x + y + 1)``\ という式を\ ``#check``\ すると、その式の型が\ ``Prop``\ であると示されます。つまり、それは命題を表しているということです。

:numref:`第%s章 <first_order_logic>`\ では、複数の世界を持つことができる多分類論理について考察した。例えば、幾何学においては、点や線を対象とする量化子を用いた一階述語論理を使用したいと考えられる。Leanでは、各分類ごとに新しい型を導入することで、このような構造をモデル化することができる。

.. code-block:: lean

    section
    -- BEGIN
    variable (Point Line : Type)
    variable (lies_on : Point → Line → Prop)
    -- END

    end

すると、2つの異なる点が1本の直線を決定するということを、以下のように表現することができる。

.. code-block:: lean

    section
    variable (Point Line : Type)
    variable (lies_on : Point → Line → Prop)

    -- BEGIN
    #check ∀ (p q : Point) (L M : Line),
            p ≠ q → lies_on p L → lies_on q L → lies_on p M →
              lies_on q M → L = M
    -- END

    end

前件においては連言ではなく含意を使用するという慣習に従っていることにご留意ください。実際、Leanは\ ``p``\ 、\ ``q``\ 、\ ``L``\ 、\ ``M``\ といったオブジェクトが\ ``lies_on``\ という関係と共に使用されているという事実から、それらがどのようなオブジェクトであるかを自動的に推論するので、もっと簡潔に次のように書くこともできたはずです。

.. code-block:: lean

    section
    variable (Point Line : Type)
    variable (lies_on : Point → Line → Prop)

    -- BEGIN
    #check ∀ p q L M, p ≠ q → lies_on p L → lies_on q L →
      lies_on p M → lies_on q M → L = M
    -- END

    end

全称量化子の使い方
------------------

Leanでは、\ ``\all``\ と記述することで普遍量化子を入力できます。\ :numref:`functions_predicates_and_relations`\ にある例は、以下のように表示されます。

.. code-block:: lean

    import Mathlib.Data.Nat.Prime

    #check ∀ x, (Even x ∨ Odd x) ∧ ¬ (Even x ∧ Odd x)
    #check ∀ x, Even x ↔ 2 ∣ x
    #check ∀ x, Even x → Even (x^2)
    #check ∀ x, Even x ↔ Odd (x + 1)
    #check ∀ x, Prime x ∧ x > 2 → Odd x
    #check ∀ x y z, x ∣ y → y ∣ z → x ∣ z

Leanでは、普遍量化子の後にカンマが必要であり、可能な限り最も広範な範囲が与えられることになっていることを覚えておいてください。例えば、\ ``∀ x, P ∨ Q``\ は\ ``∀ x, (P ∨ Q)``\ として解釈されますが、範囲を限定するには\ ``(∀ x, P) ∨ Q``\ と記述する必要があります。必要に応じて、Unicode表記の\ ``∀``\ の代わりに、通常のASCII表記の\ ``forall``\ を使用しても構いません。

したがって、リーンにおいては、普遍的な命題を証明するためのパターンは次のように表現される。

.. code-block:: lean

    section
    -- BEGIN
    variable (U : Type)
    variable (P : U → Prop)

    example : ∀ x, P x :=
    fun x ↦
    show P x from sorry
    -- END

    end

``fun x``\ は「\ ``U``\ の任意の値\ ``x``\ を定める」と読みます。束縛変数の名前は自由に変更できるため、以下のいずれかの表現でも同じ意味になります。

.. code-block:: lean

    section
    -- BEGIN
    variable (U : Type)
    variable (P : U → Prop)

    example : ∀ y, P y :=
    fun x ↦
    show P x from sorry

    example : ∀ x, P x :=
    fun y ↦
    show P y from sorry
    -- END

    end

これは普遍量化子に対する導入規則である。これは含意に対する導入規則と非常によく似ている。つまり、\ ``fun``\ を使って仮定を一時的に導入するのではなく、\ ``fun``\ を使って新しい対象\ ``y``\ を一時的に導入するのだ。（実際、これらはどちらもLeanにおける単一の内部構造を表す別の記法であり、\ ``λ``\ でも表記することができる。）

同様に、排除規則も以下のように実施される。

.. code-block:: lean

    variable (U : Type)
    variable (P : U → Prop)
    variable (h : ∀ x, P x)
    variable (a : U)

    example : P a :=
    show P a from h a

以下の表記に注目してください。\ ``P a``\ は、仮説\ ``h``\ を\ ``a``\ に「適用」することによって得られるのです。再び指摘しますが、これは含意に関する排除規則と類似しています。

使用方法の例がこちらです。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    example (h1 : ∀ x, A x → B x) (h2 : ∀ x, A x) : ∀ x, B x :=
    fun y ↦
    have h3 : A y := h2 y
    have h4 : A y → B y := h1 y
    show B y from h4 h3

以下は、\ ``have``\ の使用を避けた、さらに短い証明方法です。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example (h1 : ∀ x, A x → B x) (h2 : ∀ x, A x) : ∀ x, B x :=
    fun y ↦
    show B y from h1 y (h2 y)
    -- END

ここで手順を順を追って説明しましょう。\ ``h1``\ を\ ``y``\ に適用することで\ ``A y → B y``\ の証明が得られ、その証明を\ ``h2 y``\ に適用すると\ ``A y``\ の証明が得られます。最終的に、求めていた\ ``B y``\ の証明が完成するのです。

前章では、自然演繹法による以下の証明について考察した。

.. raw:: html

   <img src="_static/first_order_logic_in_lean.1.png">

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

同じ証明をLeanで表現したものがこちらです。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    example : (∀ x, A x) → (∀ x, B x) → (∀ x, A x ∧ B x) :=
    fun hA : ∀ x, A x ↦
      fun hB : ∀ x, B x ↦
        fun y ↦
          have Ay : A y := hA y
          have By : B y := hB y
          show A y ∧ B y from And.intro Ay By

以下は、\ ``have``\ の「匿名」バージョンを使用した別のバージョンです。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∀ x, A x) → (∀ x, B x) → (∀ x, A x ∧ B x) :=
    fun hA : ∀ x, A x ↦
      fun hB : ∀ x, B x ↦
        fun y ↦
          have : A y := hA y
          have : B y := hB y
          show A y ∧ B y from And.intro ‹A y› ‹B y›
    -- END

以下の演習では、前章で取り上げた「理髪師のパラドックス」を証明するよう求められます。これを証明するには、命題論理および先ほど学んだ全称量化子に関する規則のみを使用してください。

存在量化子の使い方
------------------

Leanでは、存在量化子\ ``∃``\ を\ ``\ex``\ と記述することで表現できる。必要に応じて、ASCII文字で表される\ ``Exists``\ を使用することもできる。導入規則は\ ``Exists.intro``\ であり、この規則には2つの引数が必要である。1つは項であり、もう1つはその項が要求される性質を満たしていることを証明するものである。

.. code-block:: lean

    variable (U : Type)
    variable (P : U → Prop)

    example (y : U) (h : P y) : ∃ x, P x :=
    Exists.intro y h

存在量化子に対する除去規則は\ ``Exists.elim``\ によって与えられている。この規則は自然演繹規則の形式に従っており、\ ``∃x, P x``\ を知っていて\ ``Q``\ を証明しようとする場合、新しい変数\ ``y``\ を導入し、\ ``P y``\ が成り立つという仮定の下で\ ``Q``\ を証明すればよいのである。

.. code-block:: lean

    variable (U : Type)
    variable (P : U → Prop)
    variable (Q : Prop)

    example (h1 : ∃ x, P x) (h2 : ∀ x, P x → Q) : Q :=
    Exists.elim h1
      (fun (y : U) (h : P y) ↦
      have h3 : P y → Q := h2 y
      show Q from h3 h)

いつものように、\ ``fun``\ 以降の\ ``y``\ のデータ型や\ ``h``\ の仮説に関する情報は省略してもかまいません。なぜならLeanは文脈からそれらを自動的に判断できるからです。\ ``show``\ を削除し、\ ``h3``\ をその証明である\ ``h2 y``\ に置き換えることで、結論の証明は短くなりますが、実質的には読むことができないほど簡潔になります。

.. code-block:: lean

    variable (U : Type)
    variable (P : U → Prop)
    variable (Q : Prop)

    -- BEGIN
    example (h1 : ∃ x, P x) (h2 : ∀ x, P x → Q) : Q :=
    Exists.elim h1
      (fun y h ↦ h2 y h)
    -- END

以下の例では、存在量化子に対する導入規則と除去規則の両方が使用されている。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    example : (∃ x, A x ∧ B x) → ∃ x, A x :=
    fun h1 : ∃ x, A x ∧ B x ↦
    Exists.elim h1
      (fun y (h2 : A y ∧ B y) ↦
      have h3 : A y := And.left h2
      show ∃ x, A x from Exists.intro y h3)

仮説に含まれている括弧に注意してください。これらを省略してしまうと、最初の\ ``∃ x``\ の後に続くすべての項がその量化子の範囲に含まれてしまいます。仮説からは、\ ``A y ∧ B y``\ を満たす\ ``y``\ が得られ、したがって特に\ ``A y``\ も満たされます。したがって、\ ``y``\ だけで結論を導き出すことができるのです。

ここで\ ``fun ... show``\ ブロックで行ったように、\ ``Exists.elim``\ の後に証明を括弧で囲むのは、時として面倒なことがあります。そういった場合には、プログラミングの世界で使われる構文を利用し、代わりにドル記号を使うことができます。Leanでは、\ ``f $ t``\ という表現は\ ``f (t)``\ と同じ意味を持ち、括弧を閉じるのを忘れる心配もありません。この方法を使えば、上記の証明を次のように書くことができます。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∃ x, A x ∧ B x) → ∃ x, A x :=
    fun h1 : ∃ x, A x ∧ B x ↦
    Exists.elim h1 $
    fun y (h2 : A y ∧ B y) ↦
    have h3 : A y := And.left h2
    show ∃ x, A x from ⟨y, h3⟩
    -- END

``And.intro``\ の場合と同様に、\ ``\<``\ や\ ``\>``\ を\ ``Exists.intro``\ の構文として使用することもできます。これは上記の例の最後の行で実際に使用されています。

この例はもっと複雑な構造をしています。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∃ x, A x ∨ B x) → (∃ x, A x) ∨ (∃ x, B x) :=
    fun h1 : ∃ x, A x ∨ B x ↦
    Exists.elim h1 $
    fun y (h2 : A y ∨ B y) ↦
    Or.elim h2
      (fun h3 : A y ↦
        have h4 : ∃ x, A x := Exists.intro y h3
        show (∃ x, A x) ∨ (∃ x, B x) from Or.inl h4)
      (fun h3 : B y ↦
        have h4 : ∃ x, B x := Exists.intro y h3
        show (∃ x, A x) ∨ (∃ x, B x) from Or.inr h4)
    -- END

再度、この文における括弧の位置に注意してください。

前章では、以下のような自然演繹による証明について考察した：

.. raw:: html

   <img src="_static/first_order_logic_in_lean.2.png">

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
   \UIM{\fa x (A(x) \to \neg B(x)) \to \neg \ex x (A(x) \wedge B(x))}
   \end{prooftree}

以下は、Leanにおける同じ含意に関する証明である。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    example : (∀ x, A x → ¬ B x) → ¬ ∃ x, A x ∧ B x :=
    fun h1 : ∀ x, A x → ¬ B x ↦
    fun h2 : ∃ x, A x ∧ B x ↦
    Exists.elim h2 $
    fun x (h3 : A x ∧ B x) ↦
    have h4 : A x := And.left h3
    have h5 : B x := And.right h3
    have h6 : ¬ B x := h1 x h4
    show False from h6 h5

ここでは、\ ``A x ∧ B x``\ を満たす値\ ``x``\ を示すために\ ``Exists.elim``\ を使用している。この名称は任意のものであり、\ ``z``\ を使っても全く問題ない。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∀ x, A x → ¬ B x) → ¬ ∃ x, A x ∧ B x :=
    fun h1 : ∀ x, A x → ¬ B x ↦
    fun h2 : ∃ x, A x ∧ B x ↦
    Exists.elim h2 $
    fun z (h3 : A z ∧ B z) ↦
    have h4 : A z := And.left h3
    have h5 : B z := And.right h3
    have h6 : ¬ B z := h1 z h4
    show False from h6 h5
    -- END

存在排除規則のもう一つの例を示します。

.. code-block:: lean

    variable (U : Type)
    variable (u : U)
    variable (P : Prop)

    example : (∃x : U, P) ↔ P :=
    Iff.intro
      (fun h1 : ∃x, P ↦
        Exists.elim h1 $
        fun x (h2 : P) ↦
        h2)
      (fun h1 : P ↦
        ⟨u, h1⟩)

これは微妙な点です。定理の命題式に\ ``u``\ が現れていないにもかかわらず、\ ``U``\ 型の変数\ ``u``\ を宣言しなければ、その証明は成立しません。これは一階述語論理とLeanで実装されている論理との違いを浮き彫りにしています。自然演繹では\ :math:`\forall x \; P(x) \to \exists x \; P(x)`\ を証明することができるが、これは私たちの証明システムが暗黙的に「論理体系内には少なくとも1つの対象が存在する」と仮定していることを意味します。一方、Leanでは\ ``(∀ x : U, P x) → ∃ x : U, P x``\ のような命題は証明できません。つまり、Leanでは型が空であることも可能であり、したがって上述の証明では\ ``U``\ の中に\ ``u``\ という要素が存在するという明示的な仮定が必要となるのです。


等号
----

リーンシンキングにおいて、自己反身性、対称性、推移性はそれぞれ\ ``Eq.refl``\ 、\ ``Eq.symm``\ 、\ ``Eq.trans``\ と呼ばれ、2番目の置換規則は\ ``Eq.subst``\ と呼ばれています。これらの概念の使い方については以下に説明します。

.. code-block:: lean

    variable (A : Type)

    variable (x y z : A)
    variable (P : A → Prop)

    example : x = x :=
    show x = x from Eq.refl x

    example : y = x :=
    have h : x = y := sorry
    show y = x from Eq.symm h

    example : x = z :=
    have h1 : x = y := sorry
    have h2 : y = z := sorry
    show x = z from Eq.trans h1 h2

    example : P y :=
    have h1 : x = y := sorry
    have h2 : P x := sorry
    show P y from Eq.subst h1 h2

上記のルール\ ``Eq.refl``\ は、それを導き出すための仮説が存在しないため、\ ``x``\ を引数として想定している。他のすべてのルールも、自らの前提を引数としている。以下に、等式に基づく推論の例を示す。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    example : y = x → y = z → x = z :=
    fun h1 : y = x ↦
    fun h2 : y = z ↦
    have h3 : x = y := Eq.symm h1
    show x = z from Eq.trans h3 h2

この証明は、もっと簡潔に書くことができる。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z :=
    fun h1 h2 ↦ Eq.trans (Eq.symm h1) h2
    -- END

タクティクモード
----------------

一般量化子 _____________________

条件文の場合と同様に、タクティクモードでは\ ``intro x``\ を使って変数を導入したり、「任意の値\ ``x : U``\ を固定したり」することもできる。これにより、目標式は\ ``∀ x, A x``\ から\ ``A x``\ に変わる。逆に、全称量化子に関する証明\ ``h : ∀ x, A x``\ がある場合で、目標式が「ある\ ``a : U``\ に対して\ ``A a``\ である」という形であれば、\ ``apply h``\ を使ってその目標式を閉じることができる。以下はタクティクモードでの例である。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example (h1 : ∀ x, A x → B x) (h2 : ∀ x, A x) : ∀ x, B x := by
      intro y
      have h3 : A y → B y := by apply h1
      show B y
      apply h3
      show A y
      apply h2
    -- END

戦略\ ``apply``\ では仮説を組み合わせることができ、残りの部分のみを提供すればよい。例えば、\ ``B y``\ を示した後にすぐに\ ``apply h1``\ を行う場合、Leanは\ ``x``\ の代わりに\ ``y``\ を提供する必要があると認識し、その後\ ``A y``\ の提示を求めるだろう。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example (h1 : ∀ x, A x → B x) (h2 : ∀ x, A x) : ∀ x, B x := by
      intro y
      show B y
      apply h1
      show A y
      apply h2
    -- END

存在量化子 _______________________

例を思い出してください。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∃ x, A x ∧ B x) → ∃ x, A x :=
    fun h1 : ∃ x, A x ∧ B x ↦
    Exists.elim h1 $
    fun y (h2 : A y ∧ B y) ↦
    have h3 : A y := And.left h2
    show ∃ x, A x from Exists.intro y h3
    -- END

タクティクモードでは、以下のような方法でこれを証明することができた。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    example : (∃ x, A x ∧ B x) → ∃ x, A x := by
      intro (h1 : ∃ x, A x ∧ B x)
      cases h1 with
      | intro y h2 =>
        show ∃ x, A x
        apply Exists.intro y
        show A x
        cases h2 with
        | intro h3 _ =>
          exact h3
    -- END

``cases h1``\ を行うことで、証明\ ``h1 : ∃ x, A x ∧ B x``\ がどのように構築されたかについて、\ ``Exists.intro y h2``\ によって\ ``y : U``\ および\ ``h2 : A y ∧ B y``\ を用いた場合という、1つの可能性しか得られない。Leanの構文では\ ``Exists.``\ は省略される。\ ``y : U``\ が与えられた場合、Leanは\ ``Exists.intro y : A y → ∃ x, A x``\ を条件文として認識する。したがって、\ ``apply Exists.intro y``\ を用いることで、目標を\ ``A x``\ から\ ``∃ x, A x``\ に変更することができる。

以前に挙げたもう一つの例です。

.. code-block:: lean

    variable (U : Type)
    variable (A B : U → Prop)

    -- BEGIN
    -- term mode
    example : (∃ x, A x ∨ B x) → (∃ x, A x) ∨ (∃ x, B x) :=
    fun h1 : ∃ x, A x ∨ B x ↦
    Exists.elim h1 $
    fun y (h2 : A y ∨ B y) ↦
    Or.elim h2
      (fun h3 : A y ↦
        have h4 : ∃ x, A x := Exists.intro y h3
        show (∃ x, A x) ∨ (∃ x, B x) from Or.inl h4)
      (fun h3 : B y ↦
        have h4 : ∃ x, B x := Exists.intro y h3
        show (∃ x, A x) ∨ (∃ x, B x) from Or.inr h4)

    -- tactic mode
    example : (∃ x, A x ∨ B x) → (∃ x, A x) ∨ (∃ x, B x) := by
      intro (h1 : ∃ x, A x ∨ B x)
      cases h1 with
      | intro y h2 =>
        cases h2 with
        | inl h3 =>
          show (∃ x, A x) ∨ (∃ x, B x)
          apply Or.inl
          show (∃ x, A x)
          apply Exists.intro y
          exact h3
        | inr h3 =>
          show (∃ x, A x) ∨ (∃ x, B x)
          apply Or.inr
          show (∃ x, B x)
          apply Exists.intro y
          exact h3

    -- term-tactic mix
    example : (∃ x, A x ∨ B x) → (∃ x, A x) ∨ (∃ x, B x) := by
      intro (h1 : ∃ x, A x ∨ B x)
      cases h1 with
      | intro y h2 =>
        cases h2 with
        | inl h3 => exact Or.inl (Exists.intro y h3)
        | inr h3 => exact Or.inr (Exists.intro y h3)
    -- END

もし\ ``apply``\ を使って証明を逆順に示したくない場合は、上記の最終例のスタイルを採用することもできます。つまり、仮定\ ``h1``\ を完全に分解した後に再び項式の形に戻すのです。

``obtain``\ という戦略は、存在量化子を除去するための\ ``cases``\ に代わる方法を提供してくれる。同様に、ある命題の証明\ ``h1 : ∃ y, P y``\ を取り、それを二つの部分\ ``⟨x, (h2 : P x)⟩ := h1``\ に分ける。この方法ではネストされた存在量化子の除去も可能であるため、以下に示す二番目の証明は、最初の証明の短縮版に過ぎない。

.. code-block:: lean

    variable (U : Type) (R : U → U → Prop)

    example : (∃ x, ∃ y, R x y) → (∃ y, ∃ x, R x y) := by
    intro (h1 : ∃ x, ∃ y, R x y)
    obtain ⟨x, (h2 : ∃ y, R x y)⟩ := h1
    obtain ⟨y, (h3 : R x y)⟩ := h2
    apply Exists.intro y
    apply Exists.intro x
    exact h3

    example : (∃ x, ∃ y, R x y) → (∃ y, ∃ x, R x y) := by
    intro (h1 : ∃ x, ∃ y, R x y)
    obtain ⟨x, ⟨y, (h3 : R x y)⟩⟩ := h1
    exact ⟨y, ⟨x, h3⟩⟩

また、「and」を構成する各要素を抽出するには、\ ``obtain``\ を使用することもできます。

.. code-block:: lean

    variable (A B : Prop)

    example : A ∧ B → B ∧ A := by
    intro (h1 : A ∧ B)
    obtain ⟨(h2 : A), (h3 : B) ⟩ := h1
    show B ∧ A
    exact ⟨h3, h2⟩


平等は________

計算は数学で重要な役割を果たすため、Lean には計算を効率よく行う手段がある。一つは\ ``rewrite``\ タクティクで、等式に従ってゴールの一部を書き換える。

例を思い出してください。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z :=
    fun h1 h2 ↦ Eq.trans (Eq.symm h1) h2
    -- END

これをタクティクモードで証明するとすれば、次のようになるだろう：

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z := by
      intro (hyx : y = x) (hyz : y = z)
      rewrite [←hyx]
      exact hyz
    -- END

カーソルを\ ``rewrite``\ の前に置くと、Leanはその時点での目標が\ ``x = z``\ を証明することだと示します。最初のコマンドにより目標が\ ``x = z``\ から\ ``y = z``\ に変更されます。\ ``hyx``\ の前にある左向きの矢印（\ ``\<-``\ として入力することもできます）は、Leanにその方程式を逆方向に使用するよう指示します。カーソルを\ ``exact``\ の前に置くと、Leanは新しい目標である\ ``y = z``\ を表示します。\ ``apply``\ のコマンドにより、\ ``hyz``\ を使用して証明が完了します。

別の方法としては、\ ``hyx``\ と\ ``hyz``\ を使って目標を書き換えることもできます。そうすると目標は\ ``x = x``\ に簡略化されます。この場合、\ ``rewrite``\ は自動的に反射性の規則が適用されます。このような書き換えはLeanにおいて非常に一般的な操作であるため、\ ``rewrite``\ の代わりに\ ``rw``\ という略記を使用することもできます。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z := by
      intro (hyx : y = x) (hyz : y = z)
      rw [←hyx]
      rw [hyz]
    -- END

実際には、角括弧を使って複数の書き換えを組み合わせることができる。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z := by
      intro (hyx : y = x) (hyz : y = z)
      rw [←hyx, hyz]
    -- END

.. code-block:: lean

    variables (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z :=
    assume h1 : y = x,
    assume h2 : y = z,
    show x = z, by rw [←h1, h2]
    -- END

``←h1``\ の後ろにカーソルを置くと、Leanはその時点での目標を表示してくれます。

戦略\ ``rewrite``\ は、双条件文を使った置き換えにも利用できます。例えば、もし私たちの目標が\ ``A ∧ B``\ であり、\ ``hAC : A ↔ C``\ および\ ``C ∧ B``\ が成り立つとわかっている場合、\ ``hAC``\ を使って\ ``A``\ を\ ``C``\ に書き換えることができ、それによって目標も\ ``C ∧ B``\ に変更できるのです。

.. code-block:: lean

    example (hAC : A ↔ C) (hCB : C ∧ B) : A ∧ B := by
      rw [hAC]
      exact hCB

以下の例では、Mathlibにある\ ``Iff``\ というレメマ、および\ ``1``\ が奇数であるという事実を用いて、\ ``1``\ が偶数ではないことを証明している。

.. code-block:: lean

    import Mathlib.Data.Nat.Prime
    open Nat

    #check odd_iff_not_even
    #check odd_one

    example : ¬ Even 1 := by
      rw [← odd_iff_not_even]
      exact odd_one


計算による証明
--------------

これからの章で見ていくように、通常の数学的証明では、このような形式で計算を行うことがよくある。

.. math::

    t_1 &= t_2 \\
     \ldots & = t_3 \\
     \ldots &= t_4 \\
     \ldots &= t_5.

Leanには、このような計算的証明をモデル化するための仕組みが備わっている。方程式の証明が必要な場合は、\ ``calc``\ という識別子を使用して証明を提供し、その後に等式の連鎖と根拠を次のような形式で記述することができる。

.. code-block:: text

    calc
      e1 = e2 := justification 1
       _ = e3 := justification 2
       _ = e4 := justification 3
       _ = e5 := justification 4

このような証明の連鎖は必要に応じて続けることができ、この例では最終的に\ ``e1 = e5``\ が証明される。各段階で使用されているのは、仮定や定理の名称である。例えば、前述の証明は次のように記述することもできる。

.. code-block:: lean

    variable (A : Type) (x y z : A)

    -- BEGIN
    example : y = x → y = z → x = z :=
    fun h1 : y = x ↦
    fun h2 : y = z ↦
    calc
      x = y := Eq.symm h1
      _ = z := h2
    -- END

いつものように、この構文は少しこだわりがあります。\ ``calc``\ の式にはコンマが使われておらず、\ ``:=``\ やアンダースコアの記述形式も正しくなければなりません。また、スペースの有無にも敏感です。変わるのは\ ``e1, e2, e3, ...``\ の式自体と、その説明文だけです。

``calc``\ 環境は\ ``rewrite``\ と組み合わせて使用すると最も強力になる。そうすることで、ライブラリにある事実を用いて式を書き換えることができるからだ。例えば、Leanのライブラリには整数に関するいくつかの基本的な恒等式が用意されている。

.. why? after `open Int` calling `add_zero` does not work

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    variable (x y z : Int)

    example : x + 0 = x :=
    Int.add_zero x

    example : 0 + x = x :=
    Int.zero_add x

    example : (x + y) + z = x + (y + z) :=
    Int.add_assoc x y z

    example : x + y = y + x :=
    Int.add_comm x y

    example : (x * y) * z = x * (y * z) :=
    Int.mul_assoc x y z

    example : x * y = y * x :=
    Int.mul_comm x y

    example : x * (y + z) = x * y + x * z :=
    Int.mul_add x y z

    example : (x + y) * z = x * z + y * z :=
    Int.add_mul x y z

整数の種類は\ ``ℤ``\ として表記することもでき、\ ``\Z``\ または\ ``\int``\ のいずれかで入力できます。整数の基本的な性質をすべて利用できるように、\ ``Mathlib.Data.Int.Defs``\ というファイルをインポートしています。（後のコード例では、見栄えを整えるために、オンライン版およびPDF版の教科書ではこの行を省略します。）例えば、\ ``Int.add_comm``\ は定理\ ``∀ x y, x + y = y + x``\ に相当します。したがって、それを\ ``s + t = t + s``\ に適用するには\ ``Int.add_comm s t``\ と記述します。これらの公理を用いて、上記の計算をLeanにおいて整数に関する定理として表現したものが以下の通りです。

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    -- BEGIN
    example (x y z : Int) : (x + y) + z = (x + z) + y :=
    calc
          (x + y) + z
        = x + (y + z) := Int.add_assoc x y z
      _ = x + (z + y) := @Eq.subst _ (λ w ↦ x + (y + z) = x + w) _ _ (Int.add_comm y z) rfl
      _ = (x + z) + y := Eq.symm (Int.add_assoc x z y)
    -- END

提供された情報だけでは不十分だったため、いくつかの暗黙の引数を埋めるために\ ``Eq.subst``\ に\ ``@``\ を使用する必要がありました。\ ``rewrite``\ を使用すると作業が簡単になりますが、ルールがどこで使用されるかを明示するための情報を提供する必要がある場合もあります。

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    -- BEGIN
    example (x y z : Int) : (x + y) + z = (x + z) + y :=
    calc
      (x + y) + z = x + (y + z) := by rw [Int.add_assoc]
              _ = x + (z + y) := by rw [Int.add_comm y z]
              _ = (x + z) + y := by rw [Int.add_assoc]
    -- END

この場合、\ ``rewrite``\ を1つだけ使用すればよいです。

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    -- BEGIN
    example (x y z : Int) : (x + y) + z = (x + z) + y :=
    by rw [Int.add_assoc, Int.add_comm y z, Int.add_assoc]
    -- END

もう一つ例を挙げましょう。

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    -- BEGIN
    variable (a b d c : Int)

    example : (a + b) * (c + d) = a * c + b * c + a * d + b * d :=
    calc
      (a + b) * (c + d) = (a + b) * c + (a + b) * d := by rw [Int.mul_add]
        _ = (a * c + b * c) + (a + b) * d         := by rw [Int.add_mul]
        _ = (a * c + b * c) + (a * d + b * d)     := by rw [Int.add_mul]
        _ = a * c + b * c + a * d + b * d         := by rw [←Int.add_assoc]
    -- END

もう一度言いますが、もっと短い証明方法も存在します。

.. code-block:: lean

    import Mathlib.Data.Int.Defs

    -- BEGIN
    variable (a b d c : Int)

    example : (a + b) * (c + d) = a * c + b * c + a * d + b * d :=
    by rw [Int.mul_add, Int.add_mul, Int.add_mul, ←Int.add_assoc]
    -- END


演習問題
--------

#. 項式モードで\ ``sorry``\ の値を入力してください。

   .. code-block:: lean

       section
         variable (A : Type)
         variable (f : A → A)
         variable (P : A → Prop)
         variable (h : ∀ x, P x → P (f x))

         -- Show the following:
         example : ∀ y, P y → P (f (f y)) :=
         sorry
       end

#. タクティクモードでは\ ``sorry``\ を入力してください。

   .. code-block:: lean

       section
         variable (U : Type)
         variable (A B : U → Prop)

         example : (∀ x, A x ∧ B x) → ∀ x, A x := by
         sorry
       end

#. ``sorry``\ の部分を、特に指定がない限り、ご自身の好みのスタイルで記入してください。

   .. code-block:: lean

       section
         variable (U : Type)
         variable (A B C : U → Prop)

         variable (h1 : ∀ x, A x ∨ B x)
         variable (h2 : ∀ x, A x → C x)
         variable (h3 : ∀ x, B x → C x)

         example : ∀ x, C x :=
         sorry
       end

#. 以下の\ ``sorry``\ の値を埋めて、理髪師のパラドックスを証明してください。

   .. code-block:: lean

       open Classical   -- not needed, but you can use it

       -- This is an exercise from Chapter 4. Use it as an axiom here.
       axiom not_iff_not_self (P : Prop) : ¬ (P ↔ ¬ P)

       example (Q : Prop) : ¬ (Q ↔ ¬ Q) :=
       not_iff_not_self Q

       section
         variable (Person : Type)
         variable (shaves : Person → Person → Prop)
         variable (barber : Person)
         variable (h : ∀ x, shaves barber x ↔ ¬ shaves x x)

         -- Show the following:
         example : False :=
         sorry
       end

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

       section
         variable (U : Type)
         variable (A B : U → Prop)

         example : (∃ x, A x) → ∃ x, A x ∨ B x :=
         sorry
       end

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

       section
         variable (U : Type)
         variable (A B : U → Prop)

         variable (h1 : ∀ x, A x → B x)
         variable (h2 : ∃ x, A x)

         example : ∃ x, B x :=
         sorry
       end

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

       variable (U : Type)
       variable (A B C : U → Prop)

       example (h1 : ∃ x, A x ∧ B x) (h2 : ∀ x, B x → C x) :
           ∃ x, A x ∧ C x :=
       sorry

#. これらの証明を完成させなさい。

   .. code-block:: lean

       variable (U : Type)
       variable (A B C : U → Prop)

       example : (¬ ∃ x, A x) → ∀ x, ¬ A x :=
       sorry

       example : (∀ x, ¬ A x) → ¬ ∃ x, A x :=
       sorry

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

       variable (U : Type)
       variable (R : U → U → Prop)

       example : (∃ x, ∀ y, R x y) → ∀ y, ∃ x, R x y :=
       sorry

#. この演習は、反射性が存在する場合には、対称性の規則と伝達性の規則が単一の規則に等価であることを示している。

   .. code-block:: lean

       theorem foo {A : Type} {a b c : A} : a = b → c = b → a = c :=
       sorry

       -- notice that you can now use foo as a rule. The curly braces mean that
       -- you do not have to give A, a, b, or c

       section
         variable (A : Type)
         variable (a b c : A)

         example (h1 : a = b) (h2 : c = b) : a = c :=
         foo h1 h2
       end

       section
         variable {A : Type}
         variable {a b c : A}

         -- replace the sorry with a proof, using foo and rfl, without using eq.symm.
         theorem my_symm (h : b = a) : a = b :=
         sorry

         -- now use foo and my_symm to prove transitivity
         theorem my_trans (h1 : a = b) (h2 : b = c) : a = c :=
         sorry
       end

#. 以下の各\ ``sorry``\ について、リストから該当する公理を代入してください。

   .. code-block:: lean

    import Mathlib.Algebra.Ring.Int

    -- these are the axioms for a commutative ring

    #check @add_assoc
    #check @add_comm
    #check @add_zero
    #check @zero_add
    #check @mul_assoc
    #check @mul_comm
    #check @mul_one
    #check @one_mul
    #check @left_distrib
    #check @right_distrib
    #check @add_left_neg
    #check @add_right_neg
    #check @sub_eq_add_neg

    variable (x y z : Int)

    theorem t1 : x - x = 0 :=
    calc
    x - x = x + -x := by rw [sub_eq_add_neg]
        _ = 0      := by rw [add_right_neg]

    theorem t2 (h : x + y = x + z) : y = z :=
    calc
    y     = 0 + y        := by rw [zero_add]
        _ = (-x + x) + y := by rw [add_left_neg]
        _ = -x + (x + y) := by rw [add_assoc]
        _ = -x + (x + z) := by rw [h]
        _ = (-x + x) + z := by rw [add_assoc]
        _ = 0 + z        := by rw [add_left_neg]
        _ = z            := by rw [zero_add]

    theorem t3 (h : x + y = z + y) : x = z :=
    calc
    x     = x + 0        := by sorry
        _ = x + (y + -y) := by sorry
        _ = (x + y) + -y := by sorry
        _ = (z + y) + -y := by rw [h]
        _ = z + (y + -y) := by sorry
        _ = z + 0        := by sorry
        _ = z            := by sorry

    theorem t4 (h : x + y = 0) : x = -y :=
    calc
    x     = x + 0        := by rw [add_zero]
        _ = x + (y + -y) := by rw [add_right_neg]
        _ = (x + y) + -y := by rw [add_assoc]
        _ = 0 + -y       := by rw [h]
        _ = -y           := by rw [zero_add]

    theorem t5 : x * 0 = 0 :=
    have h1 : x * 0 + x * 0 = x * 0 + 0 :=
      calc
        x * 0 + x * 0 = x * (0 + 0) := by sorry
                    _ = x * 0       := by sorry
                    _ = x * 0 + 0   := by sorry
    show x * 0 = 0 from t2 _ _ _ h1

    theorem t6 : x * (-y) = -(x * y) :=
    have h1 : x * (-y) + x * y = 0 :=
      calc
        x * (-y) + x * y = x * (-y + y) := by sorry
                    _ = x * 0        := by sorry
                    _ = 0            := by rw [t5 x]
    show x * (-y) = -(x * y) from t4 _ _ h1

    theorem t7 : x + x = 2 * x :=
    calc
    x + x = 1 * x + 1 * x := by rw [one_mul]
        _ = (1 + 1) * x   := sorry
        _ = 2 * x         := rfl


#. ``sorry``\ の値を埋めてください。双条件文については、\ ``rewrite``\ を代入して使用することができることを覚えておいてください。

   .. code-block:: lean

        import Mathlib.Data.Nat.Prime
        open Nat

        -- You can use the following facts.
        #check odd_add
        #check odd_mul
        #check odd_iff_not_even
        #check not_even_one

        -- Show the following:
        example : ∀ x y z : ℕ,
            Odd x → Odd y → Even z → Odd ((x * y) * (z + 1)) :=
        sorry
