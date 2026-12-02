.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

Lean における関係
=================

前章で述べたように、集合論者は集合\ :math:`A`\ 上の二項関係\ :math:`R`\ を順序対の集合として捉える。したがって、\ :math:`R(a, b)`\ は実際には\ :math:`(a, b) \in R`\ を意味する。別の見方としては、\ :math:`R`\ を関数として捉え、それを\ :math:`a`\ や\ :math:`b`\ に適用すると、\ :math:`R(a, b)`\ が成り立つという命題が返されると考えることもできる。これがLeanが採用している観点である。つまり、型\ ``A``\ 上の二項関係は関数\ ``A → A → Prop``\ である。矢印は右から左へ向かって結びつけられるので、\ ``A → A → Prop``\ は実際には\ ``A → (A → Prop)``\ を意味する。したがって、\ ``a : A``\ が与えられれば\ ``R a``\ は述語（つまり\ ``A``\ と関係があるという性質）となり、\ ``a b : A``\ が与えられれば\ ``R a b``\ は命題となる。


順序関係
--------

一階述語論理を用いることで、ある関係が反射的であるとか対称的であるとか推移的であるとかいうことを明確に表現することができる。

.. code-block:: lean

    namespace hidden

    variable {A : Type}

    def Reflexive (R : A → A → Prop) : Prop :=
    ∀ x, R x x

    def Symmetric (R : A → A → Prop) : Prop :=
    ∀ x y, R x y → R y x

    def Transitive (R : A → A → Prop) : Prop :=
    ∀ x y z, R x y → R y z → R x z

    def AntiSymmetric (R : A → A → Prop) : Prop :=
    ∀ x y, R x y → R y x → x = y

    def Irreflexive (R : A → A → Prop) : Prop :=
    ∀ x, ¬ R x x

    def Total (R : A → A → Prop) : Prop :=
    ∀ x y, R x y ∨ R y x

    end hidden

Leanは必要に応じて定義を展開するため、例えば\ ``Reflexive R``\ を\ ``∀ x, R x x``\ として扱うこともあります。

.. code-block:: lean

    namespace hidden

    variable {A : Type}

    def Reflexive (R : A → A → Prop) : Prop :=
    ∀ x, R x x

    def Symmetric (R : A → A → Prop) : Prop :=
    ∀ x y, R x y → R y x

    def Transitive (R : A → A → Prop) : Prop :=
    ∀ x y z, R x y → R y z → R x z

    def AntiSymmetric (R : A → A → Prop) : Prop :=
    ∀ x y, R x y → R y x → x = y

    -- BEGIN
    variable (R : A → A → Prop)

    example (h : Reflexive R) (x : A) : R x x := h x

    example (h : Symmetric R) (x y : A) (h1 : R x y) : R y x :=
    h x y h1

    example (h : Transitive R) (x y z : A) (h1 : R x y) (h2 : R y z) :
      R x z :=
    h x y z h1 h2

    example (h : AntiSymmetric R) (x y : A) (h1 : R x y)
        (h2 : R y x) :
      x = y :=
    h x y h1 h2
    -- END

    end hidden

コマンド\ ``variable {A : Type}``\ では、\ ``A``\ をカッコで囲んでいる。これは、それが\ *暗黙的な*\ 引数であることを示している。つまり、明示的に記述する必要はなく、Leanが引数\ ``R``\ からそれを推測できるということだ。だからこそ、\ ``Reflexive A R``\ ではなく\ ``Reflexive R``\ と記述できるのだ。Leanは\ ``R``\ が\ ``A``\ 上の二項関係であることを知っているため、\ ``A``\ 上の二項関係については自己反身性を意味していると推測できるのだ。

``h : Transitive R``\ 、\ ``h1 : R x y``\ 、\ ``h2 : R y z``\ が与えられている場合、\ ``R x z``\ を証明するために\ ``h x y z h1 h2``\ と書かなければならないのは面倒なことだ。結局のところ、\ ``h1``\ が\ ``R x y``\ であり\ ``h2``\ が\ ``R y z``\ であるという事実から、\ ``x``\ 、\ ``y``\ 、\ ``z``\ においてもトランジシティが成り立つとLeanは推論できるはずだ。実際、その情報はアンダースコアで表すこともできる。

.. code-block:: lean

    namespace hidden

    variable {A : Type}

    def Transitive (R : A → A → Prop) : Prop :=
    ∀ x y z, R x y → R y z → R x z

    -- BEGIN
    variable (R : A → A → Prop)

    example (h : Transitive R) (x y z : A) (h1 : R x y)
        (h2 : R y z) :
      R x z :=
    h _ _ _ h1 h2
    -- END

    end hidden

しかし、アンダースコアを入力するのも面倒だ。最善の解決策は、トランジシティ仮説の引数\ ``x y z``\ も暗黙的に扱うように宣言することだ。これは、定義内で変数にカッコを付けることで実現できる。

.. code-block:: lean

    namespace hidden

    variable {A : Type}

    -- BEGIN
    def Transitive' (R : A → A → Prop) : Prop :=
    ∀ {x} {y} {z}, R x y → R y z → R x z

    def Transitive (R : A → A → Prop) : Prop :=
    ∀ {x y z}, R x y → R y z → R x z

    variable (R : A → A → Prop)

    example (h : Transitive R) (x y z : A) (h1 : R x y)
        (h2 : R y z) :
      R x z :=
    h h1 h2
    -- END

    end hidden

実際、\ ``Reflexive``\ 、\ ``Symmetric``\ 、\ ``Transitive``\ といった概念はMathlib内でまさにこのような方法で定義されているため、ファイルの冒頭で\ ``import Mathlib.Init.Logic``\ と記述するだけでこれらを自由に使用することができるのです。

.. code:: lean

    import Mathlib.Init.Logic

    #check Reflexive
    #check Symmetric
    #check Transitive
    #check AntiSymmetric
    #check Irreflexive

私たちは、一時的な定義を\ ``hidden``\ という名前空間に置いています。つまり、\ ``Reflexive``\ の私たちのバージョンの完全な名前は\ ``hidden.Reflexive``\ となり、もしそのモジュールをライブラリからインポートした場合でも、ライブラリで定義されている名前と衝突することはありません。

:numref:`order_relations`\ では、厳密な半順序、つまり推移性を持ち自己反身性を持たない二項関係は非対称でもあることを示した。以下に、Leanにおけるその証明を示す。

.. code-block:: lean

    import Mathlib.Init.Logic

    variable (A : Type)
    variable (R : A → A → Prop)

    -- BEGIN
    example (h1 : Irreflexive R) (h2 : Transitive R) :
        ∀ x y, R x y → ¬ R y x := by
      intro x y
      intro (h3 : R x y)
      intro (h4 : R y x)
      have h5 : R x x := h2 h3 h4
      have h6 : ¬ R x x := h1 x
      show False
      exact h6 h5
    variable A : Type
    variable R : A → A → Prop
    -- END

数学では、中置記法や\ ``≼``\ のような記号を使って偏序関係を表すことが一般的であり、\ ``\preceq``\ と入力することでそれを表現できる。Leanもこのような表記方法をサポートしている。

.. code-block:: lean

    import Mathlib.Init.Logic

    -- BEGIN
    section
    variable (A : Type)
    variable (R : A → A → Prop)

    -- type \preceq for the symbol ≼
    local infix:50 " ≼ " => R

    example (h1 : Irreflexive R) (h2 : Transitive R) :
        ∀ x y, x ≼ y → ¬ y ≼ x := by
      intro x y
      intro (h3 : x ≼ y)
      intro (h4 : y ≼ x)
      have h5 : x ≼ x := h2 h3 h4
      have h6 : ¬ x ≼ x := h1 x
      show False
      exact h6 h5

    end
    -- END

半順序の構造とは、\ ``A``\ 型（伝統的には\ ``A``\ 集合）に、反射的で推移的かつ反対称的な二項関係\ ``le : A → A → Prop``\ （「小さいか等しい」という意味）が定義されているものである。この構造をLeanにおいて「クラス」として定義することができる。

.. code-block:: lean

    import Mathlib.Order.Basic

    namespace hidden

    -- BEGIN
    class PartialOrder (A : Type u) where
      le : A → A → Prop
      refl : Reflexive le
      trans : Transitive le
      antisymm : ∀ {a b : A}, le a b → le b a → a = b

    -- type \preceq for the symbol ≼
    local infix:50 " ≼ " => PartialOrder.le
    -- END

    end hidden

``A``\ という半順序である型があると仮定すると、それに対応する厳密半順序\ ``lt : A → A → Prop``\ （「より小さい」という意味）を定義し、それが確かに厳密順序であることを証明することができる。また、\ ``le``\ を表すための記号\ ``≺``\ も導入されており、これは\ ``\prec``\ と入力することで表記できる。

.. code-block:: lean

    import Mathlib.Tactic.Basic
    import Mathlib.Order.Basic

    namespace hidden

    class PartialOrder (A : Type u) where
      le : A → A → Prop
      refl : Reflexive le
      trans : Transitive le
      antisymm : ∀ {a b : A}, le a b → le b a → a = b

    -- type \preceq for the symbol ≼
    local infix:50 " ≼ " => PartialOrder.le

    -- BEGIN
    namespace PartialOrder
    variable {A : Type} [PartialOrder A]

    def lt (a b : A) : Prop := a ≼ b ∧ a ≠ b

    -- type \prec for the symbol ≺
    local infix:50 " ≺ " => lt

    theorem irrefl_lt (a : A) : ¬ (a ≺ a) := by
      intro (h : a ≺ a)
      have : a ≠ a := And.right h
      have : a = a := rfl
      contradiction

    theorem trans_lt {a b c : A} (h₁ : a ≺ b) (h₂ : b ≺ c) : a ≺ c :=
      have : a ≼ b := And.left h₁
      have : a ≠ b := And.right h₁
      have : b ≼ c := And.left h₂
      have : b ≠ c := And.right h₂
      have : a ≼ c := trans ‹a ≼ b› ‹b ≼ c›
      have : a ≠ c :=
        fun hac : a = c ↦
        have : c ≼ b := by rw [← hac]; assumption
        have : b = c := antisymm ‹b ≼ c› ‹c ≼ b›
        show False from ‹b ≠ c› ‹b = c›
      show a ≺ c from And.intro ‹a ≼ c› ‹a ≠ c›

    end PartialOrder
    -- END
    end hidden

変数宣言\ ``[PartialOrder A]``\ は「\ ``A``\ を半順序とみなす」と解釈できます。その後、Leanはクラス\ ``PartialOrder``\ のこの「インスタンス」を利用して、\ ``le``\ および\ ``lt``\ が何を指しているのかを判断します。

これらの証明では、名前を付けずに\ ``have``\ を使い、その結果を山括弧\ ``\f<``\ と\ ``\f>``\ 、またはタクティクモードでの\ ``assumption``\ によって参照している。推移性の証明では項モードからタクティクモードに切り替え、\ ``rewrite``\ によって\ ``a ≤ b``\ の\ ``a``\ を\ ``c``\ に置き換える。\ ``contradiction``\ は、文脈にある仮定とその否定を見つけて証明を完了するよう Lean に指示する。

``StrictPartialOrder``\ というクラスも同様の方法で定義することができ、上述の定理を用いれば、任意の（弱い）\ ``PartialOrder``\ も\ ``StrictPartialOrder``\ であることを証明できる。

.. code-block:: lean

    import Mathlib.Tactic.Basic
    import Mathlib.Order.Basic

    namespace hidden

    class PartialOrder (A : Type u) where
      le : A → A → Prop
      refl : Reflexive le
      trans : Transitive le
      antisymm : ∀ {a b : A}, le a b → le b a → a = b

    -- type \preceq for the symbol ≼
    local infix:50 " ≼ " => PartialOrder.le

    namespace PartialOrder
    variable {A : Type} [PartialOrder A]

    def lt (a b : A) : Prop := a ≼ b ∧ a ≠ b

    -- type \prec for the symbol ≺
    local infix:50 " ≺ " => PartialOrder.lt

    theorem irrefl_lt (a : A) : ¬ (a ≺ a) := by
      intro (h : a ≺ a)
      have : a ≠ a := And.right h
      have : a = a := rfl
      contradiction

    theorem trans_lt {a b c : A} (h₁ : a ≺ b) (h₂ : b ≺ c) : a ≺ c :=
      have : a ≼ b := And.left h₁
      have : a ≠ b := And.right h₁
      have : b ≼ c := And.left h₂
      have : b ≠ c := And.right h₂
      have : a ≼ c := trans ‹a ≼ b› ‹b ≼ c›
      have : a ≠ c :=
        fun hac : a = c ↦
        have : c ≼ b := by rw [← hac]; assumption
        have : b = c := antisymm ‹b ≼ c› ‹c ≼ b›
        show False from ‹b ≠ c› ‹b = c›
      show a ≺ c from And.intro ‹a ≼ c› ‹a ≠ c›

    end PartialOrder

    -- BEGIN
    class StrictPartialOrder (A : Type u) where
      lt : A → A → Prop
      irrefl : Irreflexive lt
      trans : Transitive lt

    -- type \prec for the symbol ≺
    local infix:50 " ≺ " => StrictPartialOrder.lt

    instance {A : Type} [PartialOrder A] : StrictPartialOrder A where
      lt          := PartialOrder.lt
      irrefl      := PartialOrder.irrefl_lt
      trans _ _ _ := PartialOrder.trans_lt

    example (a : A) [PartialOrder A] : ¬ a ≺ a :=
    StrictPartialOrder.irrefl a
    -- END

    end hidden

この例を示せば、\ ``PartialOrder``\ 名前空間で定義したものではなく、継承された\ ``≺``\ や\ ``StrictPartialOrder``\ に関する情報を、任意の半順序に対して利用することができるようになる。

:numref:`order_relations`\ 節でも述べたように、厳密な半順序から（弱い）半順序を定義することも可能である。以下の演習問題では、これを形式的に行ってほしい。

Mathlibでは\ ``PartialOrder``\ が私たちとほぼ同じ方法で定義されているため、私たちの定義も\ ``hidden``\ 名前空間の中に置くことで、名前空間の外では単に\ ``PartialOrder``\ ではなく\ ``hidden.PartialOrder``\ として呼ばれるようにしている。\ ``StrictPartialOrder``\ という定義は存在しないが、与えられた半順序に基づいて厳密な半順序を参照することは可能だ。Mathlibで使用されている表記法は、より一般的な\ ``≤``\ （入力\ ``\le``\ )や\ ``<``\ である。

以下にもう一つ例を示します。\ ``R``\ が型\ ``A``\ 上の二項関係であると仮定し、\ ``S x y``\ を\ ``R x y``\ と\ ``R y x``\ の両方が成り立つことを意味するように定義すると、結果として得られる関係は反射的であり、対称的でもあることがわかります。

.. code-block:: lean

    section
    axiom A : Type
    axiom R : A → A → Prop

    variable (h1 : Transitive R)
    variable (h2 : Reflexive R)

    def S (x y : A) := R x y ∧ R y x

    example : Reflexive S :=
    fun x ↦
      have : R x x := h2 x
      show S x x from And.intro this this

    example : Symmetric S :=
    fun x y ↦
    fun h : S x y ↦
    have h1 : R x y := h.left
    have h2 : R y x := h.right
    show S y x from ⟨h2, h1⟩

    end

以下の演習では、\ ``S``\ も推移的であることを証明してください。   用語解説：推移的 = 推移的な性質を持つ。

最初の例では、匿名の\ ``have``\ を使用し、その後\ ``this``\ というキーワードを使って\ ``have``\ を参照しています。2番目の例では、\ ``And.left h``\ と\ ``And.right h``\ をそれぞれ\ ``h.left``\ および\ ``h.right``\ という略称で表現しています。また、\ ``And.intro h2 h1``\ も匿名コンストラクタを使って\ ``⟨h2, h1⟩``\ と略記しています。Leanは、私たちが連言を証明しようとしていることを認識し、\ ``And.intro``\ が関連する導入原理であると判断します。角括弧はそれぞれ\ ``\<``\ および\ ``\>``\ として入力することができます。

数の順序
--------

便利なことに、LeanではMathlib内で自然数や整数などに対する通常の順序関係がすでに定義されている。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat
    variable (n m : ℕ)

    #check 0 ≤ n
    #check n < n + 1

    example : 0 ≤ n := Nat.zero_le n
    example : n < n + 1 := lt_succ_self n

    example (h : n + 1 ≤ m) : n < m + 1 :=
    have h1 : n < n + 1 := lt_succ_self n
    have h2 : n < m := lt_of_lt_of_le h1 h
    have h3 : m < m + 1 := lt_succ_self m
    show n < m + 1 from lt_trans h2 h3

Leanには、不等式関係に関する事実を証明するのに役立つ定理が多数存在する。ここでは、その中でもよく使われるものをいくつか挙げる。

.. code-block:: lean

    import Mathlib.Order.Basic

    variable (A : Type) [PartialOrder A]
    variable (a b c : A)

    #check (le_trans : a ≤ b → b ≤ c → a ≤ c)
    #check (lt_trans : a < b → b < c → a < c)
    #check (lt_of_lt_of_le : a < b → b ≤ c → a < c)
    #check (lt_of_le_of_lt : a ≤ b → b < c → a < c)
    #check (le_of_lt : a < b → a ≤ b)

``PartialOrder``\ が\ ``A``\ 上に存在すると仮定していることに注意してください。また、自然数のように、特定の領域に特有の性質も存在します。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    variable (n : ℕ)

    #check (Nat.zero_le : ∀ n : ℕ, 0 ≤ n)
    #check (Nat.lt_succ_self : ∀ n : ℕ, n < n + 1)
    #check (Nat.le_succ : ∀ n : ℕ, n ≤ n + 1)

.. TODO(Jeremy): add a section on equivalence relations


同値関係
--------

:numref:`equivalence_relations_and_equality`\ で見たように、\ *同値関係*\ とは、あるドメイン\ :math:`A`\ 上の二項関係であり、反射的であり、対称的であり、推移的であるものだ。このような関係はLeanでも後ほど見ていくが、まずは反射的で推移的な二項関係である別の種類の関係、すなわち\ *前順序*\ について定義してみよう。ここでも、この情報を記録するために\ ``class``\ を使用する。

.. code-block:: lean

    import Mathlib.Order.Basic

    namespace hidden

    variable {A : Type}

    class Preorder (A : Type u) where
      le : A → A → Prop
      refl : Reflexive le
      trans : Transitive le

    end hidden

Leanのライブラリでは、前順序について独自の定義がなされています。同じ名前を使用するためには、\ ``hidden``\ ネームスペース内に置く必要があります。Leanのライブラリでは、これらのような関係の他の性質も定義されています。

前順序の定義に基づいて、半順序を反対称的前順序として、同値関係を対称的前順序として記述することができる。

.. code-block:: lean

    import Mathlib.Order.Basic

    namespace hidden

    variable {A : Type}

    class Preorder (A : Type u) where
      le : A → A → Prop
      refl : Reflexive le
      trans : Transitive le

    class PartialOrder (A : Type u) extends Preorder A where
      antisymm : AntiSymmetric le

   class Equivalence (A : Type u) extends Preorder A where
     symm : Symmetric le

    end hidden

この定義における\ ``extends Preorder A``\ により、\ ``PartialOrder``\ は\ ``Preorder``\ からすべての定義や定理を自動的に継承するクラスとなる。特に\ ``le``\ 、\ ``refl``\ 、\ ``trans``\ は\ ``PartialOrder``\ のデータの一部となる。このようにクラスを利用することで、非常に一般的な証明（例えば前順序に関する証明など）を書き出し、それをより具体的な文脈（例えば同値関係や半順序に関する証明など）に応用することができる。

注：実際には、このようにライブラリを設計する必要はないかもしれません。なぜなら、\ ``≤``\ を半順序の表記として使用したいと思うかもしれませんが、同値関係の表記として使用したい場合もあるからです。確かに、\ ``Mathlib``\ では\ ``Equivalence``\ が\ ``PartialOrder``\ の拡張として定義されていません。

:numref:`equivalence_relations_and_equality`\ では、同値関係を定義する別の方法があると主張した。すなわち、以下の2つの性質を満たす二項関係として定義する方法である。

-  :math:`\forall a \; (a \equiv a)`
-  :math:`\forall {a, b, c} \; (a \equiv b \wedge c \equiv b \to a \equiv c)`

以下のようにして、これら2つの定義を互いに導き出す。

.. code-block:: lean

    import Mathlib.Order.Basic

    namespace hidden

    class Equivalence (A : Type u) where
      R : A → A → Prop
      refl : Reflexive R
      symm : Symmetric R
      trans : Transitive R

    local infix:50 " ~ " => Equivalence.R

    class Equivalence' (A : Type u) where
      R : A → A → Prop
      refl : Reflexive R
      trans' : ∀ {a b c}, R a b → R c b → R a c

    -- type ``≈`` as ``\~~``
    local infix:50 " ≈ " => Equivalence'.R

    section
    variable {A : Type u}

    theorem Equivalence.trans' [Equivalence A] {a b c : A} :
        a ~ b → c ~ b → a ~ c := by
      intro (hab : a ~ b)
      intro (hcb : c ~ b)
      apply trans hab
      show b ~ c
      exact symm hcb

    example [Equivalence A] : Equivalence' A where
      R := Equivalence.R
      refl := Equivalence.refl
      trans':= Equivalence.trans'

    theorem Equivalence'.symm [Equivalence' A] {a b : A} :
        a ≈ b → b ≈ a := by
      intro (hab : a ≈ b)
      have hbb : b ≈ b := Equivalence'.refl b
      show b ≈ a
      exact Equivalence'.trans' hbb hab

    theorem Equivalence'.trans [Equivalence' A] {a b c : A} :
      a ≈ b → b ≈ c → a ≈ c := by
      intro (hab : a ≈ b) (hbc : b ≈ c)
      have hcb : c ≈ b := Equivalence'.symm hbc
      show a ≈ c
      exact Equivalence'.trans' hab hcb

   example [Equivalence' A] : Equivalence A where
     R := Equivalence'.R
     refl := Equivalence'.refl
     symm _ _:= Equivalence'.symm
     trans _ _ _ := Equivalence'.trans

    end
    end hidden

定義のうちの1つでは\ ``~``\ という中置表記を使用し、もう1つでは\ ``≈``\ を使用します。（\ ``≈``\ を入力すると\ ``\~~``\ として扱われます。）\ ``instance``\ の代わりに\ ``example``\ を使用することで、実際にクラスのインスタンスを生成することを避けています。


演習問題
--------

#. 以下の証明において、\ ``sorry``\ という記述を適切に置き換えることで、厳密な半順序である\ ``R``\ から半順序である\ ``R'​``\ を構築できることを示そう。

   .. code-block:: lean

        import Mathlib.Order.Basic

        class StrictPartialOrder (A : Type u) where
          lt : A → A → Prop
          irrefl : Irreflexive lt
          trans : Transitive lt

        local infix:50 " ≺ " => StrictPartialOrder.lt

        section
        variable {A : Type u} [StrictPartialOrder A]

        def R' (a b : A) : Prop :=
        (a ≺ b) ∨ a = b

        local infix:50 " ≼ " => R'

        theorem reflR' (a : A) : a ≼ a := sorry

        theorem transR' {a b c : A} (h1 : a ≼ b) (h2 : b ≼ c) :
          a ≼ c :=
        sorry

        theorem antisymmR' {a b : A} (h1 : a ≼ b) (h2 : b ≼ a) :
          a = b :=
        sorry

        end

#. ``sorry``\ の部分には証明を記入してください。

   .. code-block:: lean

        import Mathlib.Order.Basic

        namespace hidden
        class Preorder (A : Type u) where
            le : A → A → Prop
            refl : Reflexive le
            trans : Transitive le

        namespace Preorder
        def S (a b : A) [Preorder A] : Prop := le a b ∧ le b a

        example (A : Type u) [Preorder A] {x y z : A} :
          S x y → S y z → S x z :=
        sorry

        end Preorder
        end hidden

#. 以下の2つの定理のうち、1つだけが証明可能です。どちらが正しいかを判断し、\ ``sorry``\ の部分にその証明を記入してください。

   .. code-block:: lean

         import Mathlib.Order.Basic

         axiom A : Type
         axiom a : A
         axiom b : A
         axiom c : A
         axiom R : A → A → Prop
         axiom Rab : R a b
         axiom Rbc : R b c
         axiom nRac : ¬ R a c

         -- Prove one of the following two theorems:

         theorem R_is_strict_partial_order :
           Irreflexive R ∧ Transitive R :=
         sorry

         theorem R_is_not_strict_partial_order :
           ¬(Irreflexive R ∧ Transitive R) :=
         sorry

#. 証明を完成させなさい。Mathlibの結果を利用してもよい。

   .. code-block:: lean

    import Mathlib.Data.Nat.Defs

    section
    open Nat
    variable (n m : ℕ)

    example : 1 ≤ 4 :=
    sorry

    end
