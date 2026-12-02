.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

.. Modified to correct the reStructuredText formatting of a Lean example.

Lean における関数
=================

関数と記号論理学
----------------

では、形式論的な観点から関数について考えてみましょう。前章の定義では量化子や論理記号の使用を避けてきましたが、今頃はそれらが実は隠れていることに気づいているはずです。二つの関数が\ :math:`f, g : X \to Y`\ 等しいというのは、すべての入力に対して同じ値を返す場合に限られる、という事実は次のように表現できます。

.. math::

   \forall x \in X \; (f(x) = g(x)) \leftrightarrow f = g .

この原理は「関数の拡張性」として知られており、\ :numref:`sets_in_lean_basics`\ で論じられた集合の拡張性の原理に類似している。\ :math:`\forall x \in X \; P(x)`\ という表記が\ :math:`\forall x \; (x \in X \to P(x))`\ を、\ :math:`\exists x \in X \; P(x)`\ という表記が\ :math:`\exists x \; (x \in X \wedge P(x))`\ を略していることを思い出してほしい。これにより、量化子は\ :math:`X`\ に対して相対的な意味を持つことになる。

:math:`X`\ と\ :math:`Y`\ という基本型を持つ論理的形式体系で取り扱っていると仮定すれば、集合論的な表記を使わずに済む。そうすれば\ :math:`x`\ が\ :math:`X`\ の範囲に属すると明確に指定することができる。その場合、代わりに次のように表記することになる。

.. math::

   \forall x : X \; (f(x) = g(x) \leftrightarrow f = g)

:math:`X`\ に対して量化が行われていることを示す。以降、すべての変数が何らかの型を持つと仮定するが、文脈からその型が明らかになる場合には、量化子内で型を省略することもある。

関数\ :math:`f`\ が以下の条件を満たす場合、それは単射である。

.. math::

   \forall x_1, x_2 : X \; (f(x_1) = f(x_2) \to x_1 = x_2),

そして、\ :math:`f`\ は全射である場合、それは…

.. math::

   \forall y : Y \; \exists x : X \; f(x) = y.

:math:`f : X \to Y`\ と\ :math:`g: Y \to X`\ が与えられたとき、\ :math:`g`\ は\ :math:`f`\ に対する左逆元である。

.. math::

   \forall x : X \; g(f(x)) = x.

これは一般的な命題であり、\ :math:`f`\ が\ :math:`g`\ の右逆元であるという命題と等価であることに注意してください。

論理学では、関数を定義するためにラムダ記法を使うことがよくあります。恒等関数は\ :math:`\lambda x \; x`\ で表すこともできますし、関数の定義域が\ :math:`X`\ であることを強調するために\ :math:`\lambda x : X \; x`\ を使うこともできます。\ :math:`f : X \to Y`\ と\ :math:`g : Y \to Z`\ があれば、\ :math:`g \circ f = \lambda x : X \; g(f(x))`\ を使って関数の合成\ :math:`g \circ f`\ を定義することができます。

また、\ :math:`P(x)`\ が任意の述語である場合、一階述語論理においては、\ :math:`P(x)`\ を満たす唯一の\ :math:`x`\ が存在すると主張することができます。これを\ :math:`\exists! x \; P(x)`\ と表記すると、以下の2つの命題の連言となります。

-  :math:`\exists x \; P(x)`
-  :math:`\forall x_1, x_2 \; (P(x_1) \wedge P(x_2) \to x_1 = x_2)`

同様に、次のようにも書くことができる。

.. math::

   \exists (P(x) \wedge \forall x' \; (P(x') \to x' = x)).

:math:`\exists! x \; P(x)`\ と仮定すると、以下の2つの文は等価です。

-  :math:`\exists x \; (P(x) \wedge Q(x))`
-  :math:`\forall x \; (P(x) \to Q(x))`

どちらの場合も、「\ :math:`P`\ を満たす\ :math:`x`\ は、\ :math:`Q`\ も満たす」と主張することができる。

:math:`X`\ と\ :math:`Y`\ 上の二項関係\ :math:`R`\ が関数であるためには、以下の条件を満たさなければならない。

.. math::

   \forall x \; \exists! y \; R(x,y).

その場合、論理学者は「イオタ記法」を使用するかもしれない。

.. math::

   f(x) = \iota y \; R(x, y)

:math:`f(x)`\ を、\ :math:`R(x,y)`\ を満たす唯一の\ :math:`y`\ と等しいものと定義する。もし\ :math:`R`\ がより弱い性質を満たしているならば…

.. math::

   \forall x \; \exists y \; R(x,y),

論理学者は、\ *ヒルベルト・エプシロン*\ を用いて関数を定義することがあるだろう。

.. math::

   f(x) = \varepsilon y \; R(x, y)

:math:`R(x, y)`\ を満たす\ :math:`y`\ の値を「選ぶ」ためには、上述したように、これは選択公理の暗黙的な使用に他ならない。

二階論理と高階論理
------------------

一階述語論理とは対照的に、ここ数章で考察してきたトピック들は、関数や関係を変数として扱える、より表現力の高い言語を考えることを促している。例えば、ある関数\ :math:`f : X \to Y`\ に左逆元が存在すると言う場合、それは暗に関数全体に対する量化を含んでいるのである。

.. math::

   \exists g \; \forall x \; g(f(x)) = x.

:math:`X`\ から\ :math:`Y`\ への任意の関数\ :math:`f`\ が単射であれば、その左逆元が存在すると主張するこの定理は、以下のように表現できる。

.. math::

   \forall x_1, x_2 \; (f(x_1) = f(x_2) \to x_1 = x_2) \to \exists g \; \forall x \; g(f(x)) = x.

同様に、二つの集合\ :math:`X`\ と\ :math:`Y`\ が一対一対応していると言うことは、関数\ :math:`f : X \to Y`\ の存在だけでなく、その逆関数\ :math:`f`\ の存在も意味する。別の例として、\ :numref:`functions_and_relations`\ では、あらゆる関数的関係が対応する関数を生み出し、その逆もまた真であると述べた。

これらの命題が興味深いのは、関数や関係に対して存在量化子および全称量化子が用いられているからである。このような構造は一階述語論理の範囲を超えている。一つの方法は、一階述語論理の言語を用いて、その論理体系の世界に関数や関係を対象として含めるような理論を構築することである。後ほど見るように、公理化された集合論はまさにこのようなアプローチを採用している。もう一つの方法は、一階述語論理を拡張し、関数や関係を対象とする新しい種類の量化子や変数を導入することである。これが高階述語論理の目的である。

これを行うには様々な方法がある。先に述べた関数と関係の関係を考慮すると、関係を基本として関数を定義することも、逆に関数を基本として関係を定義することも可能だ。論理学者アロンゾ・チャーチによって提唱された高階論理の以下の定式化は、後者のアプローチに基づいている。これは「単純型理論」としても知られている。

まず、基本的なタイプである\ :math:`X, Y, Z, \ldots`\ と、特別なタイプである\ :math:`\mathrm{Prop}`\ の命題から始めます。新しいタイプを構築するために、以下の2つの規則を加えます。

-  :math:`U`\ と\ :math:`V`\ が型であるならば、\ :math:`U \times V`\ も型である。
-  :math:`U`\ と\ :math:`V`\ が型であるならば、\ :math:`U \to V`\ も型である。

最初のものは、\ :math:`u`\ が\ :math:`U`\ に属し、\ :math:`v`\ が\ :math:`V`\ に属するような順序対\ :math:`(u, v)`\ の種類を表すためのものである。2番目のものは、\ :math:`U`\ から\ :math:`V`\ への関数の種類を表すためのものである。現在の単純型理論では、以下のような方法で式を構築することができる。

-  :math:`u`\ が\ :math:`U`\ の型であり、\ :math:`v`\ が\ :math:`V`\ の型であるならば、\ :math:`(u, v)`\ は\ :math:`U \times V`\ の型となる。
-  もし\ :math:`p`\ が\ :math:`U \times V`\ の型であるならば、\ :math:`(p)_1`\ は\ :math:`U`\ の型であり、\ :math:`(p)_2`\ は\ :math:`V`\ の型である。（これらは、ペア\ :math:`p`\ の最初の要素と2番目の要素を示すためのものである。）
-  :math:`x`\ が\ :math:`U`\ 型の変数であり、\ :math:`v`\ が\ :math:`V`\ 型の任意の式である場合、\ :math:`\lambda x \; v`\ は\ :math:`U \to V`\ 型となります。
-  :math:`f`\ が\ :math:`U \to V`\ の型であり、\ :math:`u`\ が\ :math:`U`\ の型であるならば、\ :math:`f(u)`\ は\ :math:`V`\ の型となる。

さらに、単純型理論は、命題を構築するために一階述語論理で利用可能なすべての手段——論理演算子、量化子、等式記号——を提供している。

:math:`X`\ と\ :math:`Y`\ の要素を\ :math:`Z`\ という型に変換する関数\ :math:`f(x, y)`\ は、\ :math:`X \times Y \to Z`\ という型のオブジェクトと見なされる。同様に、\ :math:`X`\ と\ :math:`Y`\ 上の二項関係\ :math:`R(x,y)`\ も\ :math:`X \times Y \to \mathrm{Prop}`\ という型のオブジェクトと見なされる。高階論理が「高階」であるとされるのは、関数型の操作を無限に繰り返すことができるからである。例えば、\ :math:`\mathbb{N}`\ が自然数の型であるならば、\ :math:`\mathbb{N} \to \mathbb{N}`\ は自然数から自然数への関数の型を表し、\ :math:`(\mathbb{N} \to \mathbb{N}) \to \mathbb{N}`\ は関数を引数として受け取り、自然数を返す関数\ :math:`F(f)`\ の型を表す。

私たちは高階論理の構文や規則を非常に詳細に定義していない。これらについては、より高度な論理学の教科書の中で詳しく説明されている。基本型に対する関数や関係のみを扱い、これらを反復的に構築することを許さない高階論理の範囲は、第二階論理と呼ばれる。

これらの概念は馴染み深いものだと思うはずだ。私たちはLeanにおいても、類似した表記法を用いてこれらの構造を使ってきたのだ。実際、Leanの論理は、ここで議論してきた高階論理のすべての概念を完全に包含する、さらに洗練され、表現力に富んだ論理体系なのである。

Lean における関数
-----------------

これまで議論してきた概念들がこのように明確な論理的形式を持っているという事実は、Leanにおいてそれらを定義することが容易であることを意味している。Leanにおける形式的表現と上述の非形式的表現との主な違いは、Leanでは型\ ``X``\ とその型の部分集合\ ``A : Set X``\ を区別している点にある。

リーンのライブラリでは、合成と恒等性は以下のように定義されている。

.. code-block:: lean

    namespace hidden
    -- BEGIN
    variable {X Y Z : Type}

    def comp (f : Y → Z) (g : X → Y) : X → Z :=
    fun x ↦ f (g x)

    infixr:50 " ∘ " => comp

    def id (x : X) : X :=
    x
    -- END
    end hidden

通常、2つの関数が等しいことを証明するためには\ ``funext``\ （「関数の拡張性」を指す）を使用します。

.. code-block:: lean

    variable {X Y : Type}

    -- BEGIN
    example (f g : X → Y) (h : ∀ x, f x = g x) : f = g :=
    funext h
    -- END

しかし、リーンアナリティクスでは、定義を展開し、反射性を利用して式を簡略化するだけで、いくつかの基本的な恒等式を証明することができる。

.. code-block:: lean

    import Mathlib.Tactic.Basic

    open Function
    variable {X Y Z W : Type}

    -- BEGIN
    lemma left_id (f : X → Y) : id ∘ f = f := rfl

    lemma right_id (f : X → Y) : f ∘ id = f := rfl

    theorem comp.assoc (f : Z → W) (g : Y → Z) (h : X → Y) :
      (f ∘ g) ∘ h = f ∘ (g ∘ h) := rfl

    theorem comp.left_id (f : X → Y) : id ∘ f = f := rfl

    theorem comp.right_id (f : X → Y) : f ∘ id = f := rfl
    -- END

:math:`f`\ が単射であるとか、全射であるとか、全単射であるということを、次のように定義することができる。

.. code-block:: lean

    variable {X Y Z : Type}

    -- BEGIN
    def Injective (f : X → Y) : Prop :=
    ∀ ⦃x₁ x₂⦄, f x₁ = f x₂ → x₁ = x₂

    def Surjective (f : X → Y) : Prop :=
    ∀ y, ∃ x, f x = y

    def Bijective (f : X → Y) := Injective f ∧ Surjective f
    -- END

``Injective``\ の定義において\ ``x₁``\ および\ ``x₂``\ という変数が暗黙的に含まれているということは、これらを頻繁に明示的に記述する必要がないことを意味します。具体的には、\ ``h : Injective f``\ および\ ``h₁ : f x₁ = f x₂``\ が与えられた場合、\ ``x₁ = x₂``\ を表すために\ ``h x₁ x₂ h₁``\ ではなく\ ``h h₁``\ を記述するのです。

すると、恒等関数が全単射であることを証明することができる。

.. code-block:: lean

   import Mathlib
   open Function

   namespace hidden
   variable {X Y Z : Type}

   -- BEGIN
   theorem injective_id : Injective (@id X) :=
   fun x₁ x₂ ↦
   fun H : id x₁ = id x₂ ↦
   show x₁ = x₂ from H

   theorem surjective_id : Surjective (@id X) :=
   fun y ↦
   show ∃ x, id x = y from Exists.intro y rfl

   theorem bijective_id : Bijective (@id X) :=
   And.intro injective_id surjective_id
   -- END

   end hidden

さらに興味深いことに、単射な関数の合成も単射であることを証明することができる。このように、単射の性質は連鎖的に成り立つのである。

.. code-block:: lean

    import Mathlib
    open Function

    namespace hidden
    variable {X Y Z : Type}

    -- BEGIN
    theorem Injective.comp {g : Y → Z} {f : X → Y}
        (Hg : Injective g) (Hf : Injective f) :
      Injective (g ∘ f) := by
      intro x₁ x₂ (h : (g ∘ f) x₁ = (g ∘ f) x₂)
      have : f x₁ = f x₂ := Hg h
      show x₁ = x₂
      exact Hf this

    theorem Surjective.comp {g : Y → Z} {f : X → Y}
        (hg : Surjective g) (hf : Surjective f) :
      Surjective (g ∘ f) := by
      intro z
      cases hg z with
      | intro y hy =>
        cases hf y with
        | intro x hx =>
          show ∃ a, (g ∘ f) a = z
          rw [← hy, ← hx]
          show ∃ a, (g ∘ f) a = g (f x)
          exact ⟨x, rfl⟩

    theorem Bijective.comp {g : Y → Z} {f : X → Y}
        (hg : Bijective g) (hf : Bijective f) :
      Bijective (g ∘ f) :=
    have gInj : Injective g := hg.left
    have gSurj : Surjective g := hg.right
    have fInj : Injective f := hf.left
    have fSurj : Surjective f := hf.right
    And.intro (Injective.comp gInj fInj)
      (Surjective.comp gSurj fSurj)
    -- END

    end hidden

左逆元と右逆元という概念は、期待される通りに定義されている。

.. code-block:: lean

    variable {X Y : Type}

    namespace hidden

    -- BEGIN
    -- g is a left inverse to f
    def LeftInverse (g : Y → X) (f : X → Y) : Prop :=
    ∀ x, g (f x) = x

    -- g is a right inverse to f
    def RightInverse (g : Y → X) (f : X → Y) : Prop :=
    LeftInverse f g
    -- END

    end hidden

特に、左逆元または右逆元を用いて合成すると、単位元が得られる。

.. code-block:: lean

    import Mathlib

    open Function
    section
    variable {X Y Z : Type}

    -- BEGIN
    def LeftInverse.comp_eq_id {g : Y → X} {f : X → Y} :
      LeftInverse g f → g ∘ f = id :=
    fun H ↦ funext H

    def RightInverse.comp_eq_id {g : Y → X} {f : X → Y} :
      RightInverse g f → f ∘ g = id :=
    fun H ↦ funext H
    -- END

    end

関数同士の等価性を示すためには、\ ``funext``\ を使用する必要があることに注意してください。

以下に示すように、ある関数が左逆関数を持つならばそれは単射であり、右逆関数を持つならばそれは全射である。

.. code-block:: lean

    import Mathlib

    open Function
    variable {X Y : Type}

    namespace hidden
    -- BEGIN
    theorem LeftInverse.injective {g : Y → X} {f : X → Y} :
      LeftInverse g f → Injective f := by
      intro h x₁ x₂ feq
      calc x₁ = g (f x₁) := by rw [h]
            _ = g (f x₂) := by rw [feq]
            _ = x₂       := by rw [h]

    theorem RightInverse.surjective {g : Y  → X} {f : X → Y} :
      RightInverse g f → Surjective f :=
      fun h y ↦
      let x : X := g y
      have : f x = y :=
        calc
          f x  = (f (g y)) := by rfl
             _ = y         := by rw [h y]
      show ∃ x, f x = y from Exists.intro x this
    -- END

    end hidden

``have``\ の場合と同様に、中間項を定義するために\ ``let``\ コマンドを使用しました。違いは、\ ``have``\ は\ ``Prop``\ タイプの証明項にのみ使用されるのに対し、\ ``let``\ はあらゆる項に使用できるという点です。


古典論理を使った逆関数の定義
----------------------------

前のセクションで挙げられたすべての定理はLeanライブラリに存在しており、\ ``Mathlib``\ をインポートして\ ``open Function``\ を使って関数名前空間を開くことで利用できる。

.. code-block:: lean

    import Mathlib
    open Function

    #check comp
    #check LeftInverse
    #check HasRightInverse

しかし、逆関数を定義するには古典的な推理が必要であり、それは「古典的な名前空間」を開くことによって得られる。

.. code-block:: lean

    import Mathlib
    open Classical

    section
      variable (A B : Type)
      variable (P : A → Prop)
      variable (R : A → B → Prop)

      example : (∀ x, ∃ y, R x y) → ∃ f : A → B, ∀ x, R x (f x) :=
      axiomOfChoice

      example (h : ∃ x, P x) : P (choose h) :=
      choose_spec h
    end

選択公理によれば、すべての\ ``x : X``\ に対して\ ``R x y``\ を満たす\ ``y : Y``\ が存在するならば、すべての\ ``x``\ に対してそのような\ ``y``\ を選ぶ関数\ ``f : X → Y``\ が存在する。Leanでは、この「選択公理」は、\ ``P x``\ を満たす選択\ ``x``\ が存在するという条件の下で、そのような\ ``x``\ を返す\ ``choose``\ 関数（「不定記述演算子」と呼ばれることもある）を用いて証明される。これらの構築手法を用いることで、逆関数も以下のように定義することができる。

.. code-block:: lean

    import Mathlib
    open Classical Function

    variable {X Y : Type}

    noncomputable def inverse (f : X → Y) (default : X) : Y → X :=
    fun y ↦ if h : ∃ x, f x = y then choose h else default

Leanでは、その定義が計算的なものではないと認識する必要がある。なぜなら、第一に、条件\ ``h``\ が成り立つかどうかをアルゴリズム的に判断することが不可能である可能性があり、たとえ可能であったとしても、\ ``x``\ の適切な値をアルゴリズム的に見つけ出すことが不可能である可能性があるからだ。

以下において、命題\ ``inverse_of_exists``\ は\ ``inverse``\ がその仕様を満たしていることを主張しており、続く定理は\ ``f``\ が単射である場合、\ ``inverse``\ 関数が実際に左逆関数であることを示している。

.. code-block:: lean

    import Mathlib
    open Classical Function

    variable {X Y : Type}

    noncomputable def inverse (f : X → Y) (default : X) : Y → X :=
    fun y ↦ if h : ∃ x, f x = y then choose h else default

    -- BEGIN
    theorem inverse_of_exists (f : X → Y) (default : X) (y : Y)
        (h : ∃ x, f x = y) :
      f (inverse f default y) = y := by
      have h1 : inverse f default y = choose h := dif_pos h
      have h2 : f (choose h) = y := choose_spec h
      rw [h1, h2]

    theorem is_left_inverse_of_injective (f : X → Y) (default : X)
      (injf : Injective f) :
    LeftInverse (inverse f default) f :=
      let finv := (inverse f default)
      fun x ↦
      have h1 : ∃ x', f x' = f x := Exists.intro x rfl
      have h2 : f (finv (f x)) = f x := inverse_of_exists f default (f x) h1
      show finv (f x) = x from injf h2
    -- END

Lean における関数と集合
-----------------------

:numref:`relativization_and_sorts`\ では、「2より大きいすべての素数は奇数である」といった文や「ある素数は偶数である」といった文を形式化する際に、相対化された普遍量化子や存在量化子をどのように表現するかを見てきた。同様の方法で、命題を集合に対して相対化することも可能である。記号論理において、式\ :math:`\exists x \in A \; P (x)`\ は\ :math:`\exists x \; (x \in A \wedge P(x))`\ を、式\ :math:`\forall x \in A \; P (x)`\ は\ :math:`\forall x \; (x \in A \to P(x))`\ を略して表している。

Leanでは、相対化された量化子に対する表記法も定義されている。

.. code-block:: lean

    variable (X : Type) (A : Set X) (P : X → Prop)

    #check ∀ x ∈ A, P x
    #check ∃ x ∈ A, P x

有界普遍量化子の使い方の例を以下に示します。

.. code-block:: lean

    variable (X : Type) (A : Set X) (P : X → Prop)

    -- BEGIN
    example (h : ∀ x ∈ A, P x) (x : X) (h1 : x ∈ A) : P x := h x h1
    -- END

有界量化子を用いることで、特定の集合上での関数の振る舞いについて論じることができる。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set Function

    variable {X Y : Type}
    variable (A  : Set X) (B : Set Y)

    def MapsTo (f : X → Y) (A : Set X) (B : Set Y) :=
      ∀ {x}, x ∈ A → f x ∈ B

    def InjOn (f : X → Y) (A : Set X) :=
      ∀ {x₁ x₂}, x₁ ∈ A → x₂ ∈ A → f x₁ = f x₂ → x₁ = x₂

    def SurjOn (f : X → Y) (A : Set X) (B : Set Y) := B ⊆ f '' A

``MapsTo f A B``\ という表現は、\ ``f``\ が集合\ ``A``\ の要素を集合\ ``B``\ に写像することを主張しており、\ ``InjOn f A``\ という表現は、\ ``f``\ が集合\ ``A``\ 上で単射であることを主張している。\ ``SurjOn f A B``\ という表現は、\ ``f``\ が集合\ ``A``\ の要素上で定義された関数として見なされる場合、その関数が集合\ ``B``\ 上で全射であることを主張している。これらの表現の使い方の例を以下に示す。

.. code-block:: lean

    import Mathlib.Data.Set.Basic
    open Set Function

    variable {X Y : Type}

    -- BEGIN
    variable (f : X → Y) (A : Set X) (B : Set Y)

    example (h : MapsTo f A B) (x : X) (h1 : x ∈ A) : f x ∈ B := h h1

    example (h : InjOn f A) (x₁ x₂ : X) (h1 : x₁ ∈ A) (h2 : x₂ ∈ A)
        (h3 : f x₁ = f x₂) : x₁ = x₂ :=
    h h1 h2 h3
    -- END

以下の例では、暗黙の引数を持つバージョンを使用します。式\ ``SurjOn f A B``\ は、\ ``f``\ が\ ``A``\ の要素上で定義された関数として見なされた場合、その関数が集合\ ``B``\ に対して全射であることを示しています。

これらの概念を用いることで、単射関数の合成も単射であることを証明することができる。証明の手順は前述のものと似ているが、今回は主張を\ ``A``\ および\ ``B``\ の文脈に合わせてより注意深く考える必要がある。

.. code-block:: lean

    import Mathlib.Data.Set.Function
    open Set Function

    variable {X Y Z : Type}
    variable (A : Set X) (B : Set Y)
    variable (f : X → Y) (g : Y → Z)

    -- BEGIN
    theorem InjOn.comp (fAB : MapsTo f A B) (hg : InjOn g B) (hf: InjOn f A) :
      InjOn (g ∘ f) A := by
      intro (x1 : X)
      intro (x1A : x1 ∈ A)
      intro (x2 : X)
      intro (x2A : x2 ∈ A)
      have fx1B : f x1 ∈ B := fAB x1A
      have fx2B : f x2 ∈ B := fAB x2A
      intro (h1 : g (f x1) = g (f x2))
      have h2 : f x1 = f x2 := hg fx1B fx2B h1
      show x1 = x2
      exact hf x1A x2A h2
    -- END

同様に、全射関数の合成も全射関数であることを証明することができる。

.. code-block:: lean

    import Mathlib.Data.Set.Function
    open Set Function

    variable {X Y Z : Type}
    variable (A : Set X) (B : Set Y)
    variable (f : X → Y) (g : Y → Z)

    -- BEGIN
    theorem SurjOn.comp (hg : SurjOn g B C) (hf: SurjOn f A B) :
      SurjOn (g ∘ f) A C := by
    intro z
    intro (zc : z ∈ C)
    cases hg zc with
    | intro y h1 => cases hf (h1.left) with
      | intro x h2 =>
        show ∃x, x ∈ A ∧ g (f x) = z
        apply Exists.intro x
        apply And.intro h2.left
        show g (f x) = z
        rw [h2.right]
        show g y = z
        exact h1.right
    -- END

これは、集合の像がその集合内の各要素の像の並びであることを示している。

.. code-block:: lean

  import Mathlib.Data.Set.Function
  open Set Function

  variable {X Y : Type}
  variable (A₁ A₂ : Set X)
  variable (f : X → Y)

  -- BEGIN
  theorem image_union : f '' (A₁ ∪ A₂) = f '' A₁ ∪ f '' A₂ := by
    ext y
    constructor
    . intro (h : y ∈ image f (A₁ ∪ A₂))
      cases h with
      | intro x hx =>
        have xA₁A₂ : x ∈ A₁ ∪ A₂ := hx.left
        have fxy : f x = y := hx.right
        cases xA₁A₂ with
        | inl xA₁ => exact Or.inl ⟨x, xA₁, fxy⟩
        | inr xA₂ => exact Or.inr ⟨x, xA₂, fxy⟩
    . intro (h : y ∈ image f A₁ ∪ image f A₂)
      cases h with
      | inl yifA₁ =>
        cases yifA₁ with
        | intro x hx =>
          have xA₁ : x ∈ A₁ := hx.left
          have fxy : f x = y := hx.right
          exact ⟨x, Or.inl xA₁, fxy⟩
      | inr yifA₂ => cases yifA₂ with
        | intro x hx =>
          have xA₂ : x ∈ A₂ := hx.left
          have fxy : f x = y := hx.right
          exact ⟨x, Or.inr xA₂, fxy⟩

``y ∈ image f A₁``\ という表現は\ ``∃ x, x ∈ A₁ ∧ f x = y``\ に展開されることに注意してください。したがって、\ ``x``\ の値、\ ``x ∈ A₁``\ であることを証明するもの、\ ``f x = y``\ であることを証明するもの、の3つの情報を提供する必要があります。また、\ ``f '' A``\ は\ ``image f A``\ を表す記号であることも覚えておいてください。

..
   On the eighth line of this proof, after ``Or.inl``,
   we could justify the necessary information by writing
   ``Exists.intro x (and.intro xA₁ fxy)`` in parentheses. But in this case Lean's "anonymous constructor" notation, that is, the corner brackets entered with ``\<`` and ``\>``, allow us to use the more compact expression ``⟨x, xA₁, fxy⟩``.

演習問題
--------

#. 以下の3つの証明において、\ ``sorry``\ の値を適切に埋めてください。

   .. code-block:: lean

       import Mathlib.Tactic.Basic
       import Mathlib.Algebra.Ring.Divisibility.Lemmas
       open Function Int

       def f (x : ℤ) : ℤ := x + 3
       def g (x : ℤ) : ℤ := -x
       def h (x : ℤ) : ℤ := 2 * x + 3

       example : Injective f :=
       fun x1 x2 ↦
       fun h1 : x1 + 3 = x2 + 3 ↦   -- Lean knows this is the same as f x1 = f x2
       show x1 = x2 from add_right_cancel h1

       example : Surjective f :=
         fun y ↦
         have h1 : f (y - 3) = y :=
           calc
             f (y - 3) = (y - 3) + 3 := by rfl
                     _ = y           := by rw [sub_add_cancel]
       show ∃ x, f x = y from Exists.intro (y - 3) h1

       example (x y : ℤ) (h : 2 * x = 2 * y) : x = y :=
       have h1 : 2 ≠ (0 : ℤ) := by decide  -- this tells Lean to figure it out itself
       show x = y from mul_left_cancel₀ h1 h

       example (x : ℤ) : -(-x) = x := neg_neg x

       example (A B : Type) (u : A → B) (v : B → A) (h : LeftInverse u v) :
         ∀ x, u (v x) = x :=
       h

       example (A B : Type) (u : A → B) (v : B → A) (h : LeftInverse u v) :
         RightInverse v u :=
       h

       -- fill in the sorry's in the following proofs

       example : Injective h :=
       sorry

       example : Surjective g :=
       sorry

       example (A B : Type) (u : A → B) (v1 : B → A) (v2 : B → A)
         (h1 : LeftInverse v1 u) (h2 : RightInverse v2 u) : v1 = v2 :=
       funext
         (fun x ↦
           calc
             v1 x = v1 (u (v2 x)) := by sorry
                _ = v2 x          := by sorry)

#. 次の証明の\ ``sorry``\ を埋めよ。

   .. code-block:: lean

      import Mathlib.Data.Set.Function
      open Set Function

      variable {X Y : Type}
      variable (A₁ A₂ : Set X)
      variable (f : X → Y)

      theorem image_union : f '' (A₁ ∪ A₂) = f '' A₁ ∪ f '' A₂ := by
        ext y
        constructor
        . intro (h : y ∈ image f (A₁ ∪ A₂))
          cases h with
          | intro x hx =>
            have xA₁A₂ : x ∈ A₁ ∪ A₂ := hx.left
            have fxy : f x = y := hx.right
            cases xA₁A₂ with
            | inl xA₁ => exact Or.inl ⟨x, xA₁, fxy⟩
            | inr xA₂ => exact Or.inr ⟨x, xA₂, fxy⟩
        . intro (h : y ∈ image f A₁ ∪ image f A₂)
          cases h with
          | inl yifA₁ =>
            cases yifA₁ with
            | intro x hx =>
              have xA₁ : x ∈ A₁ := hx.left
              have fxy : f x = y := hx.right
              exact ⟨x, Or.inl xA₁, fxy⟩
          | inr yifA₂ => cases yifA₂ with
            | intro x hx =>
              have xA₂ : x ∈ A₂ := hx.left
              have fxy : f x = y := hx.right
              exact ⟨x, Or.inr xA₂, fxy⟩

      -- remember, x ∈ A ∩ B is the same as x ∈ A ∧ x ∈ B
      example (x : X) (h1 : x ∈ A₁) (h2 : x ∈ A₂) : x ∈ A₁ ∩ A₂ :=
      And.intro h1 h2

      example (x : X) (h1 : x ∈ A₁ ∩ A₂) : x ∈ A₁ :=
      And.left h1

      -- Fill in the proof below.

      example : f '' (A₁ ∩ A₂) ⊆ f '' A₁ ∩ f '' A₂ := by
      intro y
      intro (h1 : y ∈ f '' (A₁ ∩ A₂))
      show y ∈ f '' A₁ ∩ f '' A₂
      sorry
