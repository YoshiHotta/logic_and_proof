.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

Lean における集合
=================

前章で述べたように、公理的集合論では異なる種類の対象を含む集合も考えられるが、数学では固定した領域\ :math:`\mathcal U`\ の部分集合を考えることの方が多い。Lean ではこの方法で集合を扱う。任意のデータ型\ ``U``\ に対して、Lean は\ ``U``\ の要素からなる集合全体を表す型\ ``Set U``\ を用意している。したがって、たとえば自然数の集合、整数の集合、自然数の対の集合について推論できる。

.. _sets_in_lean_basics:

基本事項
--------

``A : Set U``\ と\ ``x : U``\ が与えられている場合、\ ``x``\ が集合\ ``A``\ の要素であることを示すために\ ``x ∈ A``\ と書くことができる。文字\ ``∈``\ は\ ``\in``\ を使って入力することができる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)
    variable (x : U)

    #check x ∈ A
    #check A ∪ B
    #check B \ C
    #check C ∩ A
    #check Cᶜ
    #check ∅ ⊆ A
    #check B ⊆ univ

``⊆``\ 、\ ``∅``\ 、\ ``∪``\ 、\ ``∩``\ 、\ ``\``\ といった記号は、それぞれ\ ``\subeq``\ 、\ ``\empty``\ 、\ ``\un``\ 、\ ``\i``\ 、\ ``\\``\ として入力できます。型変数\ ``U``\ は、文脈から通常推測できるため、暗黙的に扱われています。全集合は\ ``univ``\ で表され、補集合は上付き文字「c」で表されます。これらは\ ``\^c``\ または\ ``\compl``\ として入力できます。このような基本的な集合論の概念はLeanのコアライブラリで定義されていますが、さらなる定理や記法については、\ ``import Mathlib.Data.Set.Basic``\ というコマンドで読み込む補助ライブラリで利用できます。このコマンドはファイルの冒頭に記述する必要があります。\ ``open Set``\ というコマンドを使用すると、\ ``Set.mem_union``\ という名前の定理を\ ``mem_union``\ として参照することができます。

以下のパターンを使用することで、\ ``A``\ が\ ``B``\ の部分集合であることを示すことができる：

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    -- term mode
    example : A ⊆ B :=
    fun x ↦
    fun (h : x ∈ A) ↦
    show x ∈ B from sorry

    -- tactic mode
    example : A ⊆ B := by
    intro x
    intro (h : x ∈ A)
    show x ∈ B
    sorry
    -- END

スローガン「\ ``A ⊆ B``\ は\ ``∀ x, x ∈ A → x ∈ B``\ と同じだ」というのは、リーンにおいては\ *定義上*\ 当てはまる。だからこそ、上述した用語や戦略が非常に馴染み深いのだ。

``A``\ と\ ``B``\ が等しいことを示すには、以下のパターンを使用できる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    -- term mode
    example : A = B :=
    eq_of_subset_of_subset
      (fun x ↦
        fun (h : x ∈ A) ↦
        show x ∈ B from sorry)
      (fun x ↦
        fun (h : x ∈ B) ↦
        show x ∈ A from sorry)
    -- END

スローガンは「\ ``A = B``\ は\ ``A ⊆ B ∧ B ⊆ A``\ と同じであり、\ ``∀ x, x ∈ A ↔ x ∈ B``\ も同じである」というものです。したがって、以下のような表現も使用できます。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    -- term mode
    example : A = B :=
    ext (fun x ↦ Iff.intro
      (fun h : x ∈ A ↦
        show x ∈ B from sorry)
      (fun h : x ∈ B ↦
        show x ∈ A from sorry))

    -- tactic mode
    example : A = B := by
      ext x
      show x ∈ A ↔ x ∈ B
      apply Iff.intro
      . show x ∈ A → x ∈ B
        intro (h : x ∈ A)
        show x ∈ B
        sorry
      . show x ∈ B → x ∈ A
        intro (h : x ∈ B)
        show x ∈ A
        sorry

    -- END

ここで、\ ``ext``\ は「拡張性」という意味です。項モードにおいて、\ ``Set.ext``\ は以下の事実を指します。

.. math::

    \forall x \; (x \in A \leftrightarrow x \in B) \to A = B.

これにより、\ :math:`A = B`\ を証明することは\ :math:`\forall x \; (x \in A \leftrightarrow x \in B)`\ を証明することに帰着し、\ :math:`\forall`\ および\ :math:`\leftrightarrow`\ の導入法を用いてそれを行うことができる。次に、戦略\ ``ext``\ とは、可能であれば\ ``Set.ext``\ を適用するよう指示するものである。使用したい変数名を指定するために\ ``ext x``\ と記す。

Leanには以下の便利な機能があります。集合に対する和集合、共通部分などの演算に関する定義規則は、「定義上」成り立つと見なされます。つまり、\ ``x ∈ A ∩ B``\ と\ ``x ∈ A ∧ x ∈ B``\ という表現はLeanにとって同じ意味を持ちます。集合に対する他の構成も同様で、例えば\ ``x ∈ A \ B``\ と\ ``x ∈ A ∧ ¬ (x ∈ B)``\ もLeanにとって同じ意味を持ちます。また、\ ``¬ (x ∈ B)``\ を\ ``x ∉ B``\ と書くこともでき、\ ``∉``\ は\ ``\notin``\ を使って表現することもできます。以下の例がこれらの機能を示しています。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : ∀ x, x ∈ A → x ∈ B → x ∈ A ∩ B :=
    fun x ↦
    fun _ : x ∈ A ↦
    fun _ : x ∈ B ↦
    show x ∈ A ∩ B from And.intro ‹x ∈ A› ‹x ∈ B›

    example : A ⊆ A ∪ B :=
    fun x ↦
    fun _ : x ∈ A ↦
    show x ∈ A ∪ B from Or.inl ‹x ∈ A›

    example : ∅ ⊆ A  :=
    fun x ↦
    fun _ : x ∈ ∅ ↦
    show x ∈ A from False.elim ‹x ∈ (∅ : Set U)›
    -- END

:numref:`definitions_and_theorems`\ で学んだように、ラベルなしで\ ``assume``\ を使用することができ、\ ``\f<``\ や\ ``\f>``\ を使ってフランス語の引用符で仮説を参照することができる。私たちは以前の例でもこの機能を利用していた。この機能がなければ、上記の例は次のように書かなければならなかっただろう。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : ∀ x, x ∈ A → x ∈ B → x ∈ A ∩ B :=
    fun x ↦
    fun hA : x ∈ A ↦
    fun hB : x ∈ B ↦
    show x ∈ A ∩ B from And.intro hA hB

    example : A ⊆ A ∪ B :=
    fun x ↦
    fun h : x ∈ A ↦
    show x ∈ A ∪ B from Or.inl h

    example : ∅ ⊆ A  :=
    fun x ↦
    fun h : x ∈ ∅ ↦
    show x ∈ A from False.elim h
    -- END

これからは、ラベルなしで\ ``fun``\ や\ ``have``\ といったコマンドを使用するようになりますが、お好みのスタイルで使っていただいて構いません。

また、最後の例では、どの空集合を指しているのかをLeanに伝えるために\ ``(∅ : Set U)``\ と記述する必要があったことにも注意してください。通常、Leanは文脈からこのような情報を推測することができる（例えば、\ ``A``\ の型が\ ``Set U``\ であることから、\ ``x ∈ A``\ を示そうとしていることがわかるなど）。しかし、この場合には少し補助が必要なのだ。

あるいは、集合を扱うために特別に設計されたLeanライブラリ内の定理を利用することもできる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : ∀ x, x ∈ A → x ∈ B → x ∈ A ∩ B :=
    fun x ↦
    fun _ : x ∈ A ↦
    fun _ : x ∈ B ↦
    show x ∈ A ∩ B from mem_inter ‹x ∈ A› ‹x ∈ B›

    example : A ⊆ A ∪ B :=
    fun x ↦
    fun h : x ∈ A ↦
    show x ∈ A ∪ B from mem_union_left B h

    example : ∅ ⊆ A  :=
    fun x ↦
    fun h : x ∈ ∅ ↦
    show x ∈ A from absurd h (not_mem_empty x)
    -- END

``absurd``\ を使えば、矛盾する2つの仮説\ ``h1 : P``\ および\ ``h2 : ¬ P``\ から任意の事実を証明することができることを覚えておいてください。ここでは、\ ``not_mem_empty x``\ がその事実\ ``x ∉ ∅``\ にあたります。Leanにおいては、\ ``#check``\ コマンドを使用することで定理の内容を確認することができます。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    -- BEGIN
    #check @mem_inter
    #check @mem_of_mem_inter_left
    #check @mem_of_mem_inter_right
    #check @mem_union_left
    #check @mem_union_right
    #check @mem_or_mem_of_mem_union
    #check @not_mem_empty
    -- END

ここでは、Leanにおける\ ``@``\ という記号によって、定理の暗黙的な引数を自動的に埋め込もうとする動作が防がれ、定理の完全な記述が表示されるようになっている。

リーンが集合をその論理的定義に基づいて特定できるという事実により、集合間の包含関係を証明することが容易になるのだ。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : A \ B ⊆ A :=
    fun x ↦
    fun h : x ∈ A \ B ↦
    show x ∈ A from And.left h

    example : A \ B ⊆ Bᶜ :=
    fun x ↦
    fun h : x ∈ A \ B ↦
    have : x ∉ B := And.right h
    show x ∈ Bᶜ from this
    -- END

再び、集合のために特別に考案された定理を利用することができる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : A \ B ⊆ A :=
    fun x ↦
    fun h : x ∈ A \ B ↦
    show x ∈ A from mem_of_mem_diff h

    example : A \ B ⊆ Bᶜ :=
    fun x ↦
    fun h : x ∈ A \ B ↦
    have : x ∉ B := not_mem_of_mem_diff h
    show x ∈ Bᶜ from this
    -- END

.. this example does not hold in lean4
   The fact that Lean has to unfold definitions means that it can be confused at times. For example, in the proof below, if you replace the last line by ``sorry``, Lean has trouble figuring out that you want it to unfold the subset symbol:

   .. code-block:: lean

        import Mathlib.Data.Set.Basic
        open Set

        variable  {U : Type}
        variable (A B : Set U)

        example : A ∩ B ⊆ B ∩ A :=
        fun x ↦
        fun h : x ∈ A ∩ B ↦
        have h1 : x ∈ A := And.left h
        have h2 : x ∈ B := And.right h
        And.intro h2 h1

   One workaround is to use the ``show`` command; in general, providing Lean with such additional information is often helpful. Another workaround is to give the theorem a name, which prompts Lean to use a slightly different method of processing the proof, fixing the problem as a lucky side effect.

..
   .. code-block:: lean

       variable  {U : Type}
       variables A B : set U

       -- BEGIN
       example : A ∩ B ⊆ B ∩ A :=
       assume x,
       assume h : x ∈ A ∩ B,
       have h1 : x ∈ A, from and.left h,
       have h2 : x ∈ B, from and.right h,
       show x ∈ B ∩ A, from sorry

       theorem my_example : A ∩ B ⊆ B ∩ A :=
       assume x,
       assume h : x ∈ A ∩ B,
       have h1 : x ∈ A, from and.left h,
       have h2 : x ∈ B, from and.right h,
       sorry
       -- END

いくつかの恒等式
----------------

前章で非形式的に証明した最初の恒等式の証明がこちらです。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
      ext x
      apply Iff.intro
      . intro (hx : x ∈ A ∩ (B ∪ C))
        have hA: x ∈ A := hx.left
        have hBC: x ∈ B ∪ C := hx.right
        cases hBC with
        | inl hB =>
          have : x ∈ A ∩ B := ⟨hA, hB⟩
          show x ∈ (A ∩ B) ∪ (A ∩ C)
          apply Or.inl
          assumption
        | inr hC =>
          have : x ∈ A ∩ C := ⟨hA, hC⟩
          show x ∈ (A ∩ B) ∪ (A ∩ C)
          apply Or.inr
          assumption
      . intro (hx : x ∈ (A ∩ B) ∪ (A ∩ C))
        cases hx with
        | inl h =>
          show x ∈ A ∩ (B ∪ C)
          apply And.intro
          . show x ∈ A
            exact h.left
          . show x ∈ B ∪ C
            apply Or.inl
            show x ∈ B
            exact h.right
        | inr h =>
          show x ∈ A ∩ (B ∪ C)
          apply And.intro
          . show x ∈ A
            exact h.left
          . show x ∈ B ∪ C
            apply Or.inr
            show x ∈ C
            exact h.right
    -- END

前章の非公式な証明よりもはるかに長くなっていることに注意してください。なぜなら、すべての詳細を丁寧に記述しているからです。残念ながら、これが必ずしも読みやすさを高めるわけではありません。長い証明は\ ``sorry``\ を使って段階的に記述することもできますし、複数の部分に分けて書くことも可能です。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    theorem inter_union_subset {x} :
        (x ∈ A ∩ (B ∪ C)) → (x ∈ (A ∩ B) ∪ (A ∩ C)) := by
      intro (hx : x ∈ A ∩ (B ∪ C))
      have hA: x ∈ A := hx.left
      have hBC: x ∈ B ∪ C := hx.right
      cases hBC with
      | inl hB =>
        have : x ∈ A ∩ B := ⟨hA, hB⟩
        show x ∈ (A ∩ B) ∪ (A ∩ C)
        apply Or.inl
        assumption
      | inr hC =>
        have : x ∈ A ∩ C := ⟨hA, hC⟩
        show x ∈ (A ∩ B) ∪ (A ∩ C)
        apply Or.inr
        assumption

    theorem inter_union_inter_subset {x} :
        (x ∈ (A ∩ B) ∪ (A ∩ C)) → (x ∈ A ∩ (B ∪ C)) := by
      intro (hx : x ∈ (A ∩ B) ∪ (A ∩ C))
      cases hx with
      | inl h =>
        show x ∈ A ∩ (B ∪ C)
        apply And.intro
        . show x ∈ A
          exact h.left
        . show x ∈ B ∪ C
          apply Or.inl
          show x ∈ B
          exact h.right
      | inr h =>
        show x ∈ A ∩ (B ∪ C)
        apply And.intro
        . show x ∈ A
          exact h.left
        . show x ∈ B ∪ C
          apply Or.inr
          show x ∈ C
          exact h.right

    example : A ∩ (B ∪ C) = (A ∩ B) ∪ (A ∩ C) := by
      ext x
      constructor
      . exact inter_union_subset A B C
      . exact inter_union_inter_subset A B C
    -- END

これら2つの定理は、\ ``A``\ 、\ ``B``\ 、\ ``C``\ という変数に依存しており、これらの変数は適用する際に引数として指定する必要があります。また、これらの定理は基礎となる型\ ``U``\ にも依存していますが、\ ``U``\ という変数は暗黙的なものとしてマークされているため、Leanは文脈からその型を自動的に判断します。

また、目標\ ``x ∈ A ∩ (B ∪ C) ↔ x ∈ A ∩ B ∪ A ∩ C``\ を各方向に分けて証明するために\ ``apply Iff.intro``\ を使用する代わりに、単純に戦略\ ``constructor``\ を使うこともできる。戦略\ ``constructor``\ も、目標\ ``A ∧ B``\ と目標\ ``∃ x, P x``\ を分けるのに有効だ。

.. code-block:: lean

        section
        variable (A B : Prop)

        example : A ∧ B := by
        constructor
        . show A
            sorry
        . show B
            sorry
        end


        section
        variable {U : Type}
        variable (P : U → Prop)
        variable (a : U)

        example : ∃ x, P x := by
        constructor
        . show P a
            sorry
        end

前章では\ :math:`(A \cap \overline B) \cup B = B`\ を示しました。以下にLeanにおけるその証明を示します。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable {U : Type}
    variable (A B C : Set U)

    -- BEGIN
    example : (A ∩ Bᶜ) ∪ B = A ∪ B :=
    calc
      (A ∩ Bᶜ) ∪ B = (A ∪ B) ∩ (Bᶜ ∪ B) := by rw [inter_union_distrib_right]
                 _ = (A ∪ B) ∩ univ     := by rw [compl_union_self]
                 _ = A ∪ B              := by rw [inter_univ]
    -- END

命題として表現すると、上記の定理は、ブール代数における任意の二つの要素\ :math:`A`\ と\ :math:`B`\ について、\ :math:`(A \wedge \neg B) \vee B = B`\ が成り立つことを示している。

..
   Lean allows us to do calculations on propositions as though they are elements of a Boolean algebra, with equality replaced by ``↔``.

.. TODO(Jeremy): put ``not_or_self`` into the library
.. TODO(Jeremy): give lists of the calculation lemmas for sets and propositions (and make sure the library has a good list)

..
   .. code-block:: lean

       import Mathlib.Logic.Basic

       theorem not_or_self (P : Prop) : (¬ P ∨ P) ↔ True :=
       Iff.intro (λ h ↦ trivial) (λ h ↦ Or.symm (em P))

       -- BEGIN
       variable (A B : Prop)

       example : (A ∧ ¬ B) ∨ B ↔ A ∨ B :=
       calc
         (A ∧ ¬ B) ∨ B ↔ (A ∨ B) ∧ (¬ B ∨ B) := by rw [and_or_right]
                     _ ↔ (A ∨ B) ∧ True      := by rw [not_or_self]
                     _ ↔ (A ∨ B)             := by rw [and_true]
       -- END


添字付き集合族
--------------

:math:`(A_i)_{i \in I}`\ が\ :math:`I`\ で添字付けられた集合族なら、\ :math:`\bigcap_{i \in I} A_i`\ はすべての\ :math:`A_i`\ の共通部分、\ :math:`\bigcup_{i \in I} A_i`\ はそれらの和集合を表す。Lean で\ ``A``\ が集合族であると指定するには、\ ``Type``\ である\ ``I``\ を使って\ ``A : I → Set U``\ と書く。つまり集合族は、型\ ``I``\ の各要素\ ``i``\ に対して集合\ ``A i``\ を返す関数である。このとき、和集合と共通部分は次のように定義できる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic

    variable {I U : Type}

    def iUnion (A : I → Set U) : Set U := { x | ∃ i : I, x ∈ A i }

    def iInter (A : I → Set U) : Set U := { x | ∀ i : I, x ∈ A i }

    section
    variable (x : U) (A : I → Set U)

    example (h : x ∈ iUnion A) : ∃ i, x ∈ A i := h
    example (h : x ∈ iInter A) : ∀ i, x ∈ A i := h
    end

これらの例は、Leanが定義を展開することで、\ ``x ∈ iInter A``\ を\ ``∀ i, x ∈ A i``\ として扱ったり、\ ``x ∈ iUnion A``\ を\ ``∃ i, x ∈ A i``\ として扱ったりできることを示している。Leanにおける普遍量化子および存在量化子の使い方を思い出したい場合は、\ :numref:`第%s章 <first_order_logic_in_lean>`\ を参照してください。そうすることで、索引付き和集合および索引付き積集合の表記法を定義することができる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic

    variable {I U : Type}

    def iUnion (A : I → Set U) : Set U := { x | ∃ i : I, x ∈ A i }
    def iInter (A : I → Set U) : Set U := { x | ∀ i : I, x ∈ A i }

    -- BEGIN

    notation3 "⋃ "(...)", "r:60:(scoped f => iUnion f) => r

    notation3 "⋂ "(...)", "r:60:(scoped f => iInter f) => r

    variable (A : I → Set U) (x : U)

    example (h : x ∈ ⋃ i, A i) : ∃ i, x ∈ A i := h
    example (h : x ∈ ⋂ i, A i) : ∀ i, x ∈ A i := h
    -- END

``⋂``\ 、\ ``⋃``\ 、\ ``\I``\ 、\ ``\Un``\ といったように入力することができる。量化子と同様に、\ ``⋃ i, A i``\ や\ ``⋂ i, A i``\ といった表記も式の中で変数\ ``i``\ を参照する。その作用範囲はできるだけ広くなる。例えば\ ``⋂ i, A i ∪ B``\ と書いた場合、Leanはそのシーケンスのi番目の要素が\ ``A i ∪ B``\ であると解釈する。より狭い範囲で作用範囲を制限したい場合は、括弧を使用する必要がある。

良いニュースは、Leanのライブラリではこの表記法を用いてインデックス付きの和集合や積集合が定義されており、その定義は\ ``import Mathlib.Order.SetNotation``\ で確認できるということです。悪いニュースは、Leanでは別の定義が採用されているため、\ ``x ∈ iInter A``\ や\ ``x ∈ iUnion A``\ は上述のように\ ``∀ i, x ∈ A i``\ や\ ``∃ i, x ∈ A i``\ と定義上等価ではないということです。しかし良い点としては、\ ``mem_iUnion``\ および\ ``mem_iInter``\ と呼ばれる2つのレメマにより、これらが等価であることが少なくとも認識されているということです。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A B : I → Set U}

    #check mem_iUnion
    #check mem_iInter

    theorem exists_of_mem_Union {x : U} (h : x ∈ ⋃ i, A i) :
        ∃ i, x ∈ A i := by
      rw [← mem_iUnion]
      assumption

    theorem mem_Union_of_exists {x : U} (h : ∃ i, x ∈ A i) :
        x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      assumption

    theorem forall_of_mem_Inter {x : U} (h : x ∈ ⋂ i, A i) :
        ∀ i, x ∈ A i := by
      rw [← mem_iInter]
      assumption

    theorem mem_Inter_of_forall {x : U} (h : ∀ i, x ∈ A i) :
        x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      assumption

``mem_iUnion``\ のレメマによれば、任意の\ ``x``\ について\ ``x ∈ ⋃ i, s i ↔ ∃ i, x ∈ s i``\ が成り立つ。これが双条件であるため、\ ``rewrite``\ を用いてその両辺の各事例を互いに置き換えることができる。

これらがどのように使用できるかの例を挙げます。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    section
    variable {I U : Type}
    variable {A B : I → Set U}


    -- BEGIN
    example : (⋂ i, A i ∩ B i) = (⋂ i, A i) ∩ (⋂ i, B i) := by
      ext x
      show x ∈ ⋂ i, A i ∩ B i ↔ x ∈ (⋂ i, A i) ∧ x ∈ ⋂ i, B i
      rw [mem_iInter, mem_iInter, mem_iInter]
      show (∀ (i : I), x ∈ A i ∧ x ∈ B i) ↔
        (∀ (i : I), x ∈ A i) ∧ (∀ (i : I), x ∈ B i)
      constructor
      . intro (h : ∀ (i : I), x ∈ A i ∧ x ∈ B i)
        show (∀ (i : I), x ∈ A i) ∧ ∀ (i : I), x ∈ B i
        constructor
        . show ∀ i, x ∈ A i
          exact fun j ↦ And.left $ h j
        . show ∀ i, x ∈ B i
          exact fun j ↦ And.right $ h j
      . intro (h : (∀ (i : I), x ∈ A i) ∧ ∀ (i : I), x ∈ B i)
        show ∀ i, x ∈ A i ∧ x ∈ B i
        exact fun j ↦ ⟨h.left j, h.right j⟩
    -- END

    end

まず外延性を適用した。次に、定義によって等しい\ ``x ∈ (⋂ i, A i) ∧ x ∈ ⋂ i, B i``\ を\ ``show``\ の後に書き、Lean に\ ``x ∈ (⋂ i, A i) ∩ (⋂ i, B i)``\ をその形で解釈させた。それから\ ``rewrite``\ を繰り返し使い、添字付き共通部分の要素であることの意味を展開した。再び show を使い、\ ``x ∈ A i ∩ B i``\ を\ ``x ∈ A i ∧ x ∈ B i``\ として解釈させた。最後に、一階述語論理だけで表されるようになった同値関係を証明した。

.. TODO(Jeremy): we can add this later
    example : (⋂ i, A i ∩ B i) = (⋂ i, A i) ∩ (⋂ i, B i) :=
    by finish [set_eq_def]

.. TODO(Jeremy): add all these to the library

さらに良いことに、交集と和集合に対する導入規則および除去規則も証明することができる。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A : I → Set U}

    theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      show ∀ i, x ∈ A i
      assumption

    theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
      rw [mem_iInter] at h
      apply h

    theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      show ∃ i, x ∈ A i
      exact ⟨i, h⟩

    theorem Union.elim {b : Prop} {x : U}
    (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
      rw [mem_iUnion] at h₁
      cases h₁ with
      | intro i hi => exact h₂ i hi

ここで\ ``rw [mem_iInter] at h``\ は、\ ``mem_iInter``\ が証明する同値関係に沿って、仮定\ ``h``\ を書き換えるよう Lean に指示している。このタクティクを実行する前後で\ ``h``\ の型を比べると、変化を確認できる。

``rewrite``\ は使用できず、導入規則と排除規則のみを用いる必要があった。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A : I → Set U}

    theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      show ∀ i, x ∈ A i
      assumption

    theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
      rw [mem_iInter] at h
      apply h

    theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      show ∃ i, x ∈ A i
      exact ⟨i, h⟩

    theorem Union.elim {b : Prop} {x : U}
    (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
      rw [mem_iUnion] at h₁
      cases h₁ with
      | intro i hi => exact h₂ i hi

    -- BEGIN
    example (x : U) : x ∈ ⋂ i, A i :=
    Inter.intro $
    fun i ↦
    show x ∈ A i from sorry

    example (x : U) (i : I) (h : x ∈ ⋂ i, A i) : x ∈ A i :=
    Inter.elim h i

    example (x : U) (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i :=
    Union.intro i h

    example (C : Prop) (x : U) (h : x ∈ ⋃ i, A i) : C :=
    Union.elim h $
    fun i ↦
    fun h : x ∈ A i ↦
    show C from sorry
    -- END

ドル記号を使うことで、証明の残りの部分に括弧を付ける手間を省くことができることを覚えておいてください。\ ``Inter.intro``\ および\ ``Inter.elim``\ の例では、インデックス付き交差を用いた証明が、普遍量化子を用いた証明と全く同じように見えます。同様に、\ ``Union.intro``\ および\ ``Union.elim``\ の例では、存在量化子に関する導入規則および除去規則が反映されています。以下の例は、導入規則および除去規則のみを用いて上記の等価性を証明したものです。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A : I → Set U}

    theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      show ∀ i, x ∈ A i
      assumption

    theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
      rw [mem_iInter] at h
      apply h

    theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      show ∃ i, x ∈ A i
      exact ⟨i, h⟩

    theorem Union.elim {b : Prop} {x : U}
    (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
      rw [mem_iUnion] at h₁
      cases h₁ with
      | intro i hi => exact h₂ i hi

    section
    -- BEGIN
    variable {I U : Type}
    variable (A : I → Set U) (B : I → Set U) (C : Set U)

    example : (⋂ i, A i ∩ B i) ⊆ (⋂ i, A i) ∩ (⋂ i, B i) :=
    fun x : U ↦
    fun h : x ∈ ⋂ i, A i ∩ B i ↦
    have h1 : x ∈ ⋂ i, A i :=
      Inter.intro $
      fun i : I ↦
      have h2 : x ∈ A i ∩ B i := Inter.elim h i
      show x ∈ A i from And.left h2
    have h2 : x ∈ ⋂ i, B i :=
        Inter.intro $
        fun i : I ↦
        have h2 : x ∈ A i ∩ B i := Inter.elim h i
        show x ∈ B i from And.right h2
    show x ∈ (⋂ i, A i) ∩ (⋂ i, B i) from And.intro h1 h2
    -- END
    end

以下の演習では、逆方向の証明を求められている。インデックス付き和集合に対する導入規則および除去規則の使い方を示す例を以下に挙げる。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A : I → Set U}

    theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      show ∀ i, x ∈ A i
      assumption

    theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
      rw [mem_iInter] at h
      apply h

    theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      show ∃ i, x ∈ A i
      exact ⟨i, h⟩

    theorem Union.elim {b : Prop} {x : U}
    (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
      rw [mem_iUnion] at h₁
      cases h₁ with
      | intro i hi => exact h₂ i hi

    section
    -- BEGIN
    variable {I U : Type}
    variable (A : I → Set U) (B : I → Set U) (C : Set U)

    example : (⋃ i, C ∩ A i) ⊆ C ∩ (⋃i, A i) :=
    fun x : U ↦
    fun h : x ∈ ⋃ i, C ∩ A i ↦
    Union.elim h $
    fun i ↦
    fun h1 : x ∈ C ∩ A i ↦
    have h2 : x ∈ C := And.left h1
    have h3 : x ∈ A i := And.right h1
    have h4 : x ∈ ⋃ i, A i := Union.intro i h3
    show x ∈ C ∩ ⋃ i, A i from And.intro h2 h4
    -- END
    end

改めてお願いしますが、以下の演習問題においては逆方向の証明も行ってください。

時には、2つの変数でインデックス付けされた\ :math:`(A_{i, j})_{i \in I, j \in J}`\ のような家族を扱いたいことがある。これもLeanでは簡単に管理できる。\ ``A : I → J → Set U``\ を宣言すれば、\ ``i : I``\ と\ ``j : J``\ が与えられたときに\ ``A i j : Set U``\ が得られるのだ。（式\ ``I → J → Set U``\ は\ ``I → (J → Set U)``\ として解釈すべきであり、そうすることで\ ``A i``\ は\ ``J → Set U``\ の型を持ち、\ ``A i j``\ は\ ``Set U``\ の型を持つことになる。）以下に、このような二重インデックス付き家族を用いた証明の例を示す。

.. code-block:: lean

    import Mathlib.Order.SetNotation
    open Set

    variable {I U : Type}
    variable {A : I → Set U}

    theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
      rw [mem_iInter]
      show ∀ i, x ∈ A i
      assumption

    theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
      rw [mem_iInter] at h
      apply h

    theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
      rw [mem_iUnion]
      show ∃ i, x ∈ A i
      exact ⟨i, h⟩

    theorem Union.elim {b : Prop} {x : U}
    (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
      rw [mem_iUnion] at h₁
      cases h₁ with
      | intro i hi => exact h₂ i hi

    -- BEGIN
    section
    variable {I U : Type}
    variable (A : I → J → Set U)

    example : (⋃i, ⋂j, A i j) ⊆ (⋂j, ⋃i, A i j) :=
    fun x : U ↦
    fun h : x ∈ ⋃i, ⋂j, A i j ↦
    Union.elim h $
    fun i ↦
    fun h1 : x ∈ ⋂ j, A i j ↦
    show x ∈ ⋂j, ⋃i, A i j from
        Inter.intro $
        fun j ↦
        have h2 : x ∈ A i j := Inter.elim h1 j
        Union.intro i h2
    end
    -- END

冪集合
------

Leanでもパワーセットを定義することができる。

.. code-block:: lean

    variable {U : Type}

    def powerset (A : Set U) : Set (Set U) := {B : Set U | B ⊆ A}

    example (A B : Set U) (h : B ∈ powerset A) : B ⊆ A :=
    h

例に示されているように、\ ``B ∈ powerset A``\ は定義上\ ``B ⊆ A``\ と同じものとなる。

実際、\ ``powerset``\ という値はLeanにおいてまさにこのような方法で定義されており、\ ``import Mathlib.Data.Set.Basic``\ や\ ``open Set``\ を行う際に利用することができます。以下にその使用例を示します。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    variable  {U : Type}
    variable (A B : Set U)

    -- BEGIN
    #check powerset A

    example : A ∈ powerset (A ∪ B) :=
    fun x ↦
    fun _ : x ∈ A ↦
    show x ∈ A ∪ B from Or.inl ‹x ∈ A›
    -- END

本質的に、この例は\ ``A ⊆ A ∪ B``\ を証明している。以下の演習では、すべての\ ``A B : Set U``\ について\ ``powerset A ⊆ powerset B``\ が成り立つことを形式的に証明してもらう。

演習問題
--------

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

        import Mathlib.Data.Set.Basic
        open Set

        variable  {U : Type}
        variable (A B C : Set U)

        -- BEGIN
        example : ∀ x, x ∈ A ∩ C → x ∈ A ∪ B :=
        sorry

        example : ∀ x, x ∈ (A ∪ B)ᶜ → x ∈ Aᶜ :=
        sorry
        -- END

#. ``sorry``\ の値を埋めてください。

   .. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set

    section
    variable {U : Type}

    /- defining "disjoint" -/

    def disj (A B : Set U) : Prop := ∀ ⦃x⦄, x ∈ A → x ∈ B → False

    example (A B : Set U) (h : ∀ x, ¬ (x ∈ A ∧ x ∈ B)) :
      disj A B :=
    fun x ↦
    fun h1 : x ∈ A ↦
    fun h2 : x ∈ B ↦
    have h3 : x ∈ A ∧ x ∈ B := And.intro h1 h2
    show False from h x h3

    -- notice that we do not have to mention x when applying
    --   h : disj A B
    example (A B : Set U) (h1 : disj A B) (x : U)
        (h2 : x ∈ A) (h3 : x ∈ B) :
      False :=
    h1 h2 h3

    -- the same is true of ⊆
    example (A B : Set U) (x : U) (h : A ⊆ B) (h1 : x ∈ A) :
      x ∈ B :=
    h h1

    example (A B C D : Set U) (h1 : disj A B) (h2 : C ⊆ A)
        (h3 : D ⊆ B) :
      disj C D :=
    sorry
    end

#. 上記に挙げられた定理\ ``Inter.intro``\ 、\ ``Inter.elim``\ 、\ ``Union.intro``\ 、\ ``Union.elim``\ を用いて、インデックス付き和集合およびインデックス付き積集合に関する以下の事実を証明しなさい。

   .. code-block:: lean

        import Mathlib.Data.Set.Basic
        import Mathlib.Order.SetNotation
        open Set

        section
        variable {I U : Type}
        variable {A B : I → Set U}

        theorem Inter.intro {x : U} (h : ∀ i, x ∈ A i) : x ∈ ⋂ i, A i := by
        rw [mem_iInter]
        show ∀ i, x ∈ A i
        assumption

        theorem Inter.elim {x : U} (h : x ∈ ⋂ i, A i) (i : I) : x ∈ A i := by
        rw [mem_iInter] at h
        apply h

        theorem Union.intro {x : U} (i : I) (h : x ∈ A i) : x ∈ ⋃ i, A i := by
        rw [mem_iUnion]
        show ∃ i, x ∈ A i
        exact ⟨i, h⟩

        theorem Union.elim {b : Prop} {x : U}
        (h₁ : x ∈ ⋃ i, A i) (h₂ : ∀ (i : I), x ∈ A i → b) : b := by
        rw [mem_iUnion] at h₁
        cases h₁ with
        | intro i hi => exact h₂ i hi

        end

        -- BEGIN
        variable {I U : Type}
        variable (A : I → Set U) (B : I → Set U) (C : Set U)

        example : (⋂ i, A i) ∩ (⋂ i, B i) ⊆ (⋂ i, A i ∩ B i) :=
        sorry

        example : C ∩ (⋃i, A i) ⊆ ⋃i, C ∩ A i :=
        sorry
        -- END

#. 以下の事実を、冪集合について証明しなさい。定理\ ``Subset.trans``\ および\ ``Subset.refl``\ を使用してもよい。

    .. code-block:: lean

        import Mathlib.Data.Set.Basic
        open Set

        -- BEGIN
        variable {U : Type}
        variable (A B C : Set U)

        -- For this exercise these two facts are useful
        example (h1 : A ⊆ B) (h2 : B ⊆ C) : A ⊆ C :=
        Subset.trans h1 h2

        example : A ⊆ A :=
        Subset.refl A

        example (h : A ⊆ B) : powerset A ⊆ powerset B :=
        sorry

        example (h : powerset A ⊆ powerset B) : A ⊆ B :=
        sorry
        -- END
