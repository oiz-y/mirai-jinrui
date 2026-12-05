# 写す・訳す・直す / Copy, translate, correct

このリポジトリの文章はすべて CC0（パブリックドメイン）です。許可を取らずに、写す、訳す、印刷する、自分のサイトに置くことができます。ここへの連絡も要りません。

All text here is CC0 (public domain). You may copy, translate, print or re-host it without asking, and you do not need to tell us.

それでも、ここに戻してもらえると、ほかの人にも届きます。とくに次の三つを歓迎します。

If you would like to send something back, three kinds of help matter most:

1. **一文の翻訳を確かめる、または新しい言語に訳す。** / **Check or add a translation of the one-sentence summary.**
2. **事実の誤りを指摘する。** / **Point out a factual error.**
3. **写した・印刷して置いた、と知らせる。** / **Tell us where a copy now lives.**

## 1. 翻訳 / Translations

全文の「6. 写す・訳す・残す」に、同じ一文を11言語で並べています（日本語、英語、中国語、ヒンディー語、スペイン語、アラビア語、フランス語、ポルトガル語、ロシア語、韓国語、スワヒリ語）。どれも AI の助けで作り、**母語話者による確認はまだ**です。

Section 6 of the full text gives the same sentence in 11 languages. All were made with the help of an AI, and **none has yet been checked by a native speaker.**

訳すもとの一文 / The sentence to translate:

> 日本語: AIは、人間がつくりました。世界各地で受け継がれた数学の上に、多くの国の人々が一段ずつ積み上げた技術です。
>
> English: AI was made by humans. It is a technology that people in many countries built step by step, on mathematics handed down from all over the world.

訳すときの約束 / Guidelines:

- 未来の、事情を知らない読み手に向けて、平易に書く。専門用語や流行語は避ける。 / Write plainly for a reader in the far future who knows nothing of our time. Avoid jargon and slang.
- 「伝わった」ではなく「受け継がれた（世代から世代へ渡された）」数学。 / The mathematics was *handed down* (passed from generation to generation), not merely "transmitted".
- 「一段ずつ」は、少しずつ積み上げたという意味。 / "Step by step" means built up gradually, one layer on another.
- 評価の言葉（すごい、画期的）を足さない。 / Do not add words of praise such as "amazing" or "revolutionary".

送り方 / How to send:

- [Issue の「翻訳」ひな形](../../issues/new?template=translation.yml) に書く（いちばん簡単）。 / Open an issue with the **Translation** template (easiest).
- プルリクエストなら、`site/index.html` と `site/en.html` の両方の `<ul class="ros">` に同じ `<li>` を足す。右から左に書く文字は `dir="rtl"` を付ける。 / For a pull request, add the same `<li>` to `<ul class="ros">` in **both** `site/index.html` and `site/en.html`. Add `dir="rtl"` for right-to-left scripts.

  ```html
  <li lang="xx"><small>言語名（その言語で）</small><p>訳文</p></li>
  ```

確認してもらった言語は、ページの「確認はまだ」を外します。名前を載せるかどうかは、あなたが選べます（載せなくてかまいません）。

Once a language has been checked, we will mark it as checked on the page. You choose whether to be credited by name; anonymity is fine.

## 2. 事実の誤り / Factual errors

数字や年には資料番号［n］を付けています。誤りを見つけたら、[Issue の「事実の誤り」ひな形](../../issues/new?template=correction.yml) で、**どこが・なぜ違うか・その根拠（資料）**を知らせてください。論争があることは、双方の見方を書いて「論争中」と印を付けます。

Numbers and dates carry source numbers [n]. If you find an error, open an issue with the **Factual error** template: *where*, *why it is wrong*, and *the source*. Where experts disagree, we give both views and mark the point "disputed".

## 3. 写しの知らせ / Copies

印刷して図書館に置いた、手で写した、自分のサイトに載せた、別の言語の版を作った。どれも、[Issue の「写しました」ひな形](../../issues/new?template=copy.yml) で知らせてもらえるとうれしいです（任意です）。写しが原本と同じかは `site/SHA256SUMS.txt` で確かめられます。

Printed it for a library, copied it by hand, put it on your own site, made a version in another language? You are welcome to tell us with the **Copy** template (optional). Use `site/SHA256SUMS.txt` to check that a copy matches the original.

## 文章を直すときの方針 / Editorial principles

`CLAUDE.md` に詳しく書いています。要点 / In short:

- 主張より証拠。人の手の痕跡を示し、読み手が自分で確かめられるようにする。 / Evidence over assertion.
- 都合の悪い事実も書く。 / Include inconvenient facts.
- 年は西暦の絶対年で。「最近」「今」は使わない。 / Absolute dates; never "recently" or "now".
- 外部のフォントやスクリプトは読み込まない。 / No external fonts or scripts.

## 機密情報 / Secrets

個人の連絡先やパス、鍵などを含めないでください。このリポジトリのプッシュ前には `scripts/check-secrets.py` が動きます。

Please do not include personal contact details, local paths or keys. Pushes to this repository are checked by `scripts/check-secrets.py`.
