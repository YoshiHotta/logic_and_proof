.. 日本語版に向けて改変したファイルです。原著者と配布条件は NOTICE および LICENSE を参照してください。


*全称量化子*

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.1.png">

.. raw:: latex

   \begin{quote}
   \AXM{A(x)}
   \RLM{\mathord{\forall}\mathrm{I}}
   \UIM{\fa y A(y)}
   \DP
   \quad\quad
   \AXM{\fa x A(x)}
   \RLM{\mathord{\forall}\mathrm{E}}
   \UIM{A(t)}
   \DP
   \end{quote}

導入規則において、\ :math:`x`\ はどの未取り消し仮説においても自由変数であってはならない。除去規則においては、\ :math:`t`\ は\ :math:`A`\ に含まれる束縛変数と衝突しない任意の項であってよい。

*存在量化子*

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.2.png">

.. raw:: latex

   \begin{quote}
   \AXM{A(t)}
   \RLM{\mathord{\exists}\mathrm{I}}
   \UIM{\exists  x A(x)}
   \DP
   \quad\quad
   \AXM{\exists  x A(x)}
   \AXM{}
   \RLM{1}
   \UIM{A(y)}
   \noLine
   \UIM{\vdots}
   \noLine
   \UIM{B}
   \RLM{1 \;\; \mathord{\exists}\mathrm{E}}
   \BIM{B}
   \DP
   \end{quote}

導入規則において、\ :math:`t`\ は\ :math:`A`\ に含まれるどの束縛変数とも衝突しない任意の項であってよい。除去規則においては、\ :math:`y`\ は\ :math:`B`\ や未取り消しの仮説の中で自由変数であってはならない。

*等号*

.. raw:: html

   <img src="_static/natural_deduction_for_first_order_logic.3.png">

.. raw:: latex

   \begin{center}
   \AXM{}
   \RLM{\mathrm{refl}}
   \UIM{t = t}
   \DP
   \quad
   \AXM{s = t}
   \RLM{\mathrm{symm}}
   \UIM{t = s}
   \DP
   \quad
   \AXM{r = s}
   \AXM{s = t}
   \RLM{\mathrm{trans}}
   \BIM{r = t}
   \DP
   \\
   \ \\
   \AXM{s = t}
   \RLM{\mathrm{subst}}
   \UIM{r(s) = r(t)}
   \DP
   \quad
   \AXM{s = t}
   \RLM{\mathrm{subst}}
   \AXM{P(s)}
   \BIM{P(t)}
   \DP
   \end{center}

厳密に言えば、\ :math:`\mathrm{refl}`\ と2番目の置換規則だけが必要です。その他の規則はこれらから導き出すことができます。
