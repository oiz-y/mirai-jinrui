# 未来の人類へ。AIは、人間がつくりました。

ピラミッドが「宇宙人が作った」と言われるように、記録が失われると、AIも「当時の人類に作れたはずがない」と誤解されるかもしれません。
このサイトは、AIが人間の手で一段ずつ積み上げられた技術であることを未来に伝えるための記録です。

- 公開URL: https://de3id4hdqx6ju.cloudfront.net/ （英語版: `/en.html`、プレーンテキスト版: `/mirai-jinrui.txt`）
- 本文のライセンス: **CC0**（パブリックドメイン）。許可なく複製・改変・再配布・翻訳できます。

*To the people of the future: AI was made by humans. This repository holds a small static site that records how AI was built, step by step, over about 170 years. All text is CC0.*

## 中身

| 内容 | 目的 |
|---|---|
| 年表（1854〜2024年） | 名前のわかる人々が、いつ何をしたか。停滞した「AIの冬」も含める |
| なぜ急に現れたように見えたのか | 「当時の人類に作れたはずがない」という誤解の芯に答える |
| もう一度つくるなら、この順番で | 砂からAIまでの依存関係 |
| 確かめるための資料 | 一次資料（論文・本）の著者と原題。未来の人が自分で確かめられるように |
| 同じ言葉を、いくつもの言語で | ロゼッタストーンにならい、核となるメッセージを10言語で |

## 構成

```
site/index.html         日本語版（本体）。CSS・JSは中に含め、1ファイルで完結
site/en.html            英語版（全文）。index.html と内容をそろえる
site/mirai-jinrui.txt   プレーンテキスト版（scripts/build-txt.py が生成。手で編集しない）
site/og.png, og-en.png  SNS共有用の画像（scripts/make-og.py が生成）
site/robots.txt         クローラーとアーカイブを歓迎する設定
site/sitemap.xml        検索エンジン向けのページ一覧
infra/template.yaml     AWS CloudFormation（非公開S3 + CloudFront OAC）
scripts/deploy.sh       インフラ作成・更新 → テキスト版生成 → アップロード → キャッシュ削除
scripts/build-txt.py    HTMLからプレーンテキスト版を作る（Python標準ライブラリのみ）
scripts/make-og.py      OGP画像を作る（Pillowが必要）
scripts/preview.sh      ローカル確認用サーバー
```

方針:

- ビルド工程やフレームワークは入れない。HTMLはそのままブラウザで開ける。
- 外部から読み込むのは Google Fonts だけ。読み込めなくても、端末のフォントで全文が読める。
- JavaScript はコピーボタンだけ。JSが動かなくても全文が読める（ボタンは表示されない）。
- ライト・ダーク両対応。印刷すると白黒で読みやすい形になる。

## 文章を直すとき

1. `site/index.html` と `site/en.html` の両方を直す（年表・資料・本文は2つでそろえる）
2. 年表の事実は、出典で確かめてから変える
3. `./scripts/preview.sh` で http://localhost:8000 を開いて確認
4. `./scripts/deploy.sh` で公開（テキスト版はこの中で作り直される）

階段の年や見出しを変えたときは、`python3 scripts/make-og.py` でOGP画像も作り直す。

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
