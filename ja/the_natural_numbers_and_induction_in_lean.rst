.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。

.. _the_natural_numbers_and_induction_in_lean:

Lean における自然数と数学的帰納法
=================================

Lean における帰納法と再帰
-------------------------

Leanでは内部的に、自然数は公理的に定義された\ ``zero``\ および\ ``succ``\ という演算から帰納的に生成される型として定義されている。

.. code-block:: lean

    namespace hidden

    open Nat

    -- BEGIN
    inductive Nat : Type
    | zero : Nat
    | succ : Nat → Nat
    -- END
    end hidden

この教科書のオンライン版で、このテキストをエディタにコピーするボタンをクリックすると、\ ``namespace hidden``\ や\ ``end hidden``\ といった表現でテキストが囲まれていることがわかります。これにより、定義された識別子\ ``hidden.Nat``\ 、\ ``hidden.Nat.zero``\ 、\ ``hidden.Nat.succ``\ はLeanライブラリにある識別子と衝突するのを避けることができます。以下では、例文の中でライブラリに定義されているオブジェクトと重複する場所についても同様の処理を行います。unicode記号\ ``ℕ``\ は、\ ``\N``\ や\ ``\nat``\ を使って入力すると、\ ``Nat``\ と同義のものとして扱われます。

``Nat``\ を帰納的に定義された型として宣言することで、再帰を用いて関数を定義したり、帰納法によって定理を証明したりすることができる。例えば、前章で紹介された最初の2つの再帰的定義は以下の通りである。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    def two_pow : ℕ → ℕ
    | 0        => 1
    | (succ n) => 2 * two_pow n

    def fact : ℕ → ℕ
    | 0        => 1
    | (succ n) => (succ n) * fact n

加算と数値の定義は、Leanが\ ``succ n``\ と\ ``n + 1``\ を本質的に同じものとして認識するようになっているため、これらの定義を以下のように書くこともできる。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    def two_pow : ℕ → ℕ
    | 0       => 1
    | (n + 1) => 2 * two_pow n

    def fact : ℕ → ℕ
    | 0       => 1
    | (n + 1) => (n + 1) * fact n
    -- END

``m^n``\ という関数を定義したい場合は、\ ``m``\ の値を決定し、2番目の引数に対して再帰処理を行うことで実現できる。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    def pow (m : ℕ) : ℕ → ℕ
    | 0        => 1
    | (n + 1)  => (pow m n) * m
    -- END

実際、Leanのライブラリでは、自然数\ ``Nat.pow``\ に対するべき乗関数はこのように定義されている。

Leanは、このようなより複雑な形の再帰も正しく解釈するのに十分賢い。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    def fib : ℕ → ℕ
    | 0        => 0
    | 1        => 1
    | (n + 2)  => fib (n + 1) + fib n

再帰によって関数を定義するだけでなく、帰納法を用いて定理を証明することもできる。Leanでは、再帰定義の各項が新たな恒等式を生み出す。例えば、上述の\ ``pow``\ の定義に含まれる2つの項から、以下の2つの定理が導かれる。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (n : ℕ) : Nat.pow n 0 = 1 := rfl
    example (m n : ℕ) : Nat.pow m (n+1) = (Nat.pow m n) * m := rfl
    -- END

「Lean」では、指数関数を表すための一般的な表記法が定義されている。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (n : ℕ) : n^0 = 1 := rfl
    example (m n : ℕ) : m^(n+1) = m^n * m := rfl

    #check @Nat.pow_zero
    #check @Nat.pow_succ
    -- END

注意してほしいのは、\ ``Nat.pow``\ の定義の第二項に\ ``m * Nat.pow m n``\ を代用してもよかったということだ。もちろん、乗法の交換律を用いればこれら2つの定義が等価であることを証明できるが、帰納法を用いれば乗法の結合律と性質\ ``1 * m = m``\ 、\ ``m * 1 = m``\ のみを使っても同様に証明できる。これは非常に有用なことだ。なぜなら、べき関数は乗法が交換律を満たさない場合、例えば行列乗算のような状況でもよく用いられるからだ。この定理はLeanを用いて以下のように証明することができる。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (m n : ℕ) : m^(succ n) = m * m^n := by
      induction n with
      | zero =>
        show m^(succ 0) = m * m^0
        calc
            m^(succ 0) = m^0 * m := by rw [Nat.pow_succ]
                     _ = 1 * m   := by rw [Nat.pow_zero]
                     _ = m       := by rw [Nat.one_mul]
                     _ = m * 1   := by rw [Nat.mul_one]
                     _ = m * m^0 := by rw [Nat.pow_zero]
      | succ n ih =>
        show m^(succ (succ n)) = m * m^(succ n)
        calc
          m^(succ (succ n)) = m^(succ n) * m   := by rw [Nat.pow_succ]
                          _ = (m * m^n) * m    := by rw [ih]
                          _ = m * (m^n * m)    := by rw [Nat.mul_assoc]
                          _ = m * m^(succ n)    := by rw [Nat.pow_succ]
    -- END

これはLeanにおける典型的な帰納法による証明例である。この証明は戦略\ ``induction n with``\ から始まり、これは戦略\ ``cases n with``\ と似ているが、後続のケースにおいて帰納仮説\ ``ih``\ も提供される。より短い証明も以下の通りである：

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (m n : ℕ) : m^(succ n) = m * m^n := by
      induction n with
      | zero =>
        show m^(succ 0) = m * m^0
        rw [Nat.pow_succ, Nat.pow_zero, Nat.one_mul, Nat.mul_one]
      | succ n ih =>
        show m^(succ (succ n)) = m * m^(succ n)
        rw [Nat.pow_succ, Nat.pow_succ, ← Nat.mul_assoc, ← ih, Nat.pow_succ]
    -- END

``rewrite``\ の証明は段階的に書いていくことができる。エラーメッセージを確認することで、これまでの進行状況を確認し、Leanがどの程度進んでいるかを把握することができる。

もう一つの帰納法による証明例として、\ ``m^(n + k) = m^n * m^k``\ という恒等式の証明を示します。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (m n k : ℕ) : m^(n + k) = m^n * m^k := by
      induction n with
      | zero =>
        show m^(0 + k) = m^0 * m^k
        calc m^(0 + k) = m^k       := by rw [Nat.zero_add]
                     _ = 1 * m^k   := by rw [Nat.one_mul]
                     _ = m^0 * m^k := by rw [Nat.pow_zero]
      | succ n ih =>
        show m^(succ n + k) = m^(succ n) * m^k
        calc
          m^(succ n + k) = m^(succ (n + k)) := by rw [Nat.succ_add]
                      _ = m * m^(n + k)    := by rw [Nat.pow_succ']
                      _ = m * (m^n * m^k)    := by rw [ih]
                      _ = (m * m^n) * m^k  := by rw [Nat.mul_assoc]
                      _ = m^(succ n) * m^k := by rw [Nat.pow_succ']
    -- END

同じパターンに注目してください。\ ``n``\ に対して帰納を行うと、基礎ケースおよび帰納ステップはいずれも慣例的なものです。この定理はライブラリでは\ ``pow_add``\ と呼ばれており、やはり少し工夫を凝らせば、\ ``rewrite``\ を用いて証明を短縮することができます。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    -- BEGIN
    example (m n k : ℕ) : m^(n + k) = m^n * m^k := by
      induction n with
      | zero =>
        show m^(0 + k) = m^0 * m^k
        rw [Nat.zero_add, Nat.pow_zero, Nat.one_mul]
      | succ n ih =>
        show m^(succ n + k) = m^(succ n) * m^k
        rw [Nat.succ_add, Nat.pow_succ', ih, ← Nat.mul_assoc, Nat.pow_succ']
    -- END

``calc``\ を使用して証明をより明確にすることには、ためらうべきではありません。また、\ ``calc``\ と\ ``rewrite``\ を併用し、\ ``calc``\ を使って計算的証明の構造を整え、\ ``rewrite``\ を使って各論証ステップを補完することもできることを覚えておいてください。

Lean における算術演算の定義
---------------------------

実際、Leanにおいて加算と乗算は基本的に\ :numref:`defining_arithmetic_operations`\ に記述されているように定義されている。加算の定義式は自己反身性によって成り立つが、\ ``add_zero``\ および\ ``add_succ``\ という名称でも呼ばれている。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    variable (m n : ℕ)

    -- BEGIN
    example : m + 0 = m := Nat.add_zero m
    example : m + succ n = succ (m + n) := Nat.add_succ m n
    -- END

同様に、前件関数や乗算についても定義式が存在する。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    -- BEGIN
    #check @Nat.pred_zero
    #check @Nat.pred_succ
    #check @Nat.mul_zero
    #check @Nat.mul_succ
    -- END

:numref:`defining_arithmetic_operations`\ で証明された5つの命題は以下の通りである。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    namespace hidden

    -- BEGIN
    theorem succ_pred (n : ℕ) : n ≠ 0 → succ (pred n) = n := by
      intro (hn : n ≠ 0)
      cases n with
      | zero => exact absurd rfl (hn : 0 ≠ 0)
      | succ n => rw [Nat.pred_succ]
    -- END
    end hidden

注意しましょう。ここでは\ ``induction``\ を使用する必要はなく、\ ``cases``\ のみを使用します。代わりに、項式モードで次の命題を証明します。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    namespace hidden

    -- BEGIN
    theorem zero_add (n : Nat) : 0 + n = n :=
      match n with
      | zero => show 0 + 0 = 0 from rfl
      | succ n =>
        show 0 + succ n = succ n from calc
          0 + succ n = succ (0 + n) := by rfl
                   _ = succ n := by rw [zero_add n]
    -- END

    end hidden

``match``\ という表記方法は\ ``induction``\ と非常に似ていますが、\ ``ih``\ のように帰納仮説に名前を付けることはできません。代わりに、帰納仮説を\ ``zero_add n : 0 + n = n``\ と呼びます。同じ場所で\ ``zero_add (succ n)``\ を使用すると循環参照になり、Leanではエラーが発生しますので注意してください。

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    namespace hidden

    -- BEGIN
    theorem succ_add (m n : Nat) : succ m + n = succ (m + n) :=
      match n with
      | 0 => show succ m + 0 = succ (m + 0) from rfl
      | n + 1 =>
        show succ m + succ n = succ (m + succ n) from calc
             succ m + succ n = succ (succ m + n) := by rfl
                           _ = succ (succ (m + n)) := by rw [succ_add m n]
                           _ = succ (m + succ n) := by rfl
    -- END

    end hidden

注意していただきたいのは、今回は\ ``match``\ のケースで\ ``0``\ と\ ``n + 1``\ を使用したという点です。以下が最後の2つのケースです：

.. code-block:: lean

    import Mathlib.Data.Nat.Defs

    open Nat

    namespace hidden

    -- BEGIN
    theorem add_assoc (m n k : Nat) : m + n + k = m + (n + k) :=
      match k with
      | 0 => show m + n + 0 = m + (n + 0) from by
        rw [Nat.add_zero, Nat.add_zero]
      | k + 1 => show m + n + succ k = m + (n + (succ k)) from by
        rw [add_succ, add_assoc m n k, add_succ, add_succ]

    theorem add_comm (m n : Nat) : m + n = n + m :=
      match n with
      | 0 => show m + 0 = 0 + m from by rw [Nat.add_zero, Nat.zero_add]
      | n + 1 => show m + succ n = succ n + m from calc
          m + succ n = succ (m + n) := by rw [add_succ]
                   _ = succ (n + m) := by rw [add_comm m n]
                   _ = succ n + m   := by rw [succ_add]
    -- END

    end hidden



演習問題
--------

#. 各\ `sorry`\ の位置に証明を代入することで、\ :numref:`defining_arithmetic_operations`\ に記載されている等式のできるだけ多くを形式的に証明しなさい。

   .. code-block:: lean

        import Mathlib.Data.Nat.Defs

        open Nat

        --1.a.
        example : ∀ m n k : Nat, m * (n + k) = m * n + m * k := sorry

        --1.b.
        example : ∀ n : Nat, 0 * n = 0 := sorry

        --1.c.
        example : ∀ n : Nat, 1 * n = n := sorry

        --1.d.
        example : ∀ m n k : Nat, (m * n) * k = m * (n * k) := sorry

        --1.e.
        example : ∀ m n : Nat, m * n = n * m := sorry

#. 各\ `sorry`\ の位置を証明で置き換えることにより、\ :numref:`arithmetic_on_the_natural_numbers`\ に記載されている等式のできるだけ多くを形式的に証明しなさい。

   .. code-block:: lean

        import Mathlib.Data.Nat.Defs

        open Nat

        --2.a.
        example : ∀ m n k : Nat, n ≤ m → n + k ≤ m + k := sorry

        --2.b.
        example : ∀ m n k : Nat, n + k ≤ m + k → n ≤ m := sorry

        --2.c.
        example : ∀ m n k : Nat, n ≤ m → n * k ≤ m * k := sorry

        --2.d.
        example : ∀ m n : Nat, m ≥ n → m = n ∨ m ≥ n+1 := sorry

        --2.e.
        example : ∀ n : Nat, 0 ≤ n := sorry
