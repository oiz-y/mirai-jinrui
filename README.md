# 未来の人類へ。AIは、人間がつくりました。

ピラミッドが「宇宙人が作った」と言われるように、記録が失われると、AIも「当時の人類に作れたはずがない」と誤解されるかもしれません。
このサイトは、AIが人間の手で一段ずつ積み上げられた技術であることを未来に伝えるための記録です。

- 公開URL: https://de3id4hdqx6ju.cloudfront.net/ （英語版 `/en.html`、A4一枚版 `/card.html`・`/card.pdf`、テキスト版 `/mirai-jinrui.txt`、ASCII英語版 `/mirai-jinrui-en-ascii.txt`）
- 本文のライセンス: **CC0**（パブリックドメイン）。許可なく複製・改変・再配布・翻訳できます。

*To the people of the future: AI was made by humans. This repository holds a small static site that shows the traces of the human hands that built AI. All text is CC0.*

## 中身（第2版）

主張するより、人の手の痕跡を示して、読み手が自分で確かめられるようにする。

| 節 | 内容 |
|---|---|
| 冒頭 | 一文と一段落の要約。理論・機械・データ・人とお金の「四つの流れ」が合わさってAIになる図 |
| 1. AIとは何だったか | 言語モデルの仕組み。「人がつくった」の意味（品種改良のたとえ）。紙と鉛筆で再現できるパーセプトロン |
| 2. 人の手の痕跡 | 働いた人々（研究者、データを整えた人、書いた人、評価した人、異議を唱えた人）、規模、作業日誌、年表（1843〜2024年） |
| 3. なぜ急に現れたように見えたのか | 「当時の人類に作れたはずがない」という誤解の芯に答える |
| 4. 確かめるための資料 | 一次資料33件、博物館、言葉の説明 |
| 5. この文書について | なぜ、誰が、どこまで、どのくらい確かか |
| 6. 写す・訳す・残す | 今の人にお願いしたいこと。一文を10言語で |

長さの違う4つの版がある: 一文 → 一段落 → A4一枚 → 全文。

## 構成

```
site/index.html                 日本語の全文。CSS・JSは中に含め、1ファイルで完結
site/en.html                    英語の全文。index.html と内容をそろえる
site/card.html, card-en.html    A4一枚版（印刷用）
site/card.pdf, card-en.pdf      A4一枚版のPDF（ブラウザで印刷して作る。1ページに収める）
site/mirai-jinrui.txt           日本語＋英語のテキスト版（scripts/build-txt.py が生成）
site/mirai-jinrui-en-ascii.txt  英語のASCII版（同上）
site/og.png, og-en.png          SNS共有用の画像（scripts/make-og.py が生成）
site/robots.txt, sitemap.xml    クローラーとアーカイブ向け
infra/template.yaml             AWS CloudFormation（非公開S3 + CloudFront OAC）
scripts/deploy.sh               インフラ作成・更新 → テキスト版生成 → アップロード → キャッシュ削除
scripts/build-txt.py            HTMLからテキスト版を作る（Python標準ライブラリのみ）
scripts/make-og.py              OGP画像を作る（Pillowが必要）
scripts/preview.sh              ローカル確認用サーバー
```

方針:

- ビルド工程やフレームワークは入れない。HTMLはそのままブラウザで開ける。
- 外部から読み込むのは Google Fonts だけ。読み込めなくても、端末のフォントで全文が読める。
- JavaScript はコピーボタンだけ。JSが動かなくても全文が読める（ボタンは表示されない）。
- ライト・ダーク両対応。印刷すると白黒で読みやすい形になる。

## 文章を直すとき

文章の方針は `CLAUDE.md` にまとめてある。

1. `site/index.html` と `site/en.html` の両方を直す。要約が変わるなら A4一枚版とロゼッタの一文もそろえる
2. 事実は出典で確かめてから変え、資料番号［n］を付ける
3. `./scripts/preview.sh` で http://localhost:8000 を開いて確認
4. A4一枚版を変えたら、印刷してPDFで保存し直す（1ページに収まるか確かめる）
5. `./scripts/deploy.sh` で公開（テキスト版はこの中で作り直される）

見出しや冒頭の図を変えたときは、`python3 scripts/make-og.py` でOGP画像も作り直す。

## AWS に公開

必要なもの: AWS CLI v2、Python 3

```bash
aws login                       # または aws configure / aws sso login
aws sts get-caller-identity     # 正しいアカウントか確認
./scripts/deploy.sh
```

- 初回は CloudFront の作成に10〜20分ほどかかる。2回目以降はすぐ終わる。
- スタック名とリージョンは環境変数で変えられる: `STACK_NAME=my-site AWS_REGION=us-east-1 ./scripts/deploy.sh`
- 費用の目安: アクセスが少なければ月数十円程度。

独自ドメインを使う場合は、us-east-1 の ACM で証明書を発行し、`infra/template.yaml` の Distribution に `Aliases` と `ViewerCertificate` を追加する。そのうえで、ページ内の `https://de3id4hdqx6ju.cloudfront.net` をすべて新しいドメインに置き換える。

## 削除

```bash
aws cloudformation delete-stack --stack-name mirai-jinrui-site
```

S3バケットは誤削除防止のため `Retain` にしてある。不要なら中身を空にしてから手動で削除する。

## 長く残すために

ひとつの場所だけに頼らず、複数の場所に置く。

- Internet Archive の [Save Page Now](https://web.archive.org/save) に公開URLを保存する
- GitHub に公開リポジトリとして置く（Software Heritage にも収集される）
- Zenodo に登録して DOI を取得する
- 印刷して紙で残す
