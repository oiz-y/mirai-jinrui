# 未来の人類へ。AIは、人間がつくりました。

ピラミッドが「宇宙人が作った」と言われるように、記録が失われると、AIも「当時の人類に作れたはずがない」と誤解されるかもしれません。
このサイトは、AIが人間の手で一段ずつ積み上げられた技術であることを未来に伝えるための記録です。

- 公開URL: https://de3id4hdqx6ju.cloudfront.net/ （英語版 `/en.html`、やさしい日本語版 `/yasashii.html`、やさしい英語版 `/easy.html`、言葉を使わない版 `/plate.html`、A4一枚版 `/card.html`・`/card.pdf`、手で写す用紙 `/utsushi.html`、授業キット `/jugyou.html`（英語 `/lesson.html`）、写して置く一枚 `/AI-WAS-MADE-BY-HUMANS.txt`、テキスト版 `/mirai-jinrui.txt`、ASCII英語版 `/mirai-jinrui-en-ascii.txt`、制作の記録 `/log.txt`）
- 本文のライセンス: **CC0**（パブリックドメイン）。許可なく複製・改変・再配布・翻訳できます。

手伝ってもらえること（翻訳の確認、事実の誤りの指摘、写しの知らせ）は [CONTRIBUTING.md](CONTRIBUTING.md) にまとめています。

## English

**To the people of the future: AI was made by humans.**

Some people say aliens built the pyramids. When records are lost, people may one day say the same of AI: that the humans of the time could not have made it. This is a public-domain record, written in December 2026 CE, of the human hands that built AI, step by step, on mathematics handed down from all over the world.

It shows evidence rather than assertion: the researchers and their papers, the factory workers, the people who labelled data and rated answers, the work logs, the lawsuits, the electricity. It gives a timeline from 628 to 2024 CE, answers common questions (did AI make itself? was it magic?), and lists 42 sources so that any reader can check.

- **Read:** [full English text](https://de3id4hdqx6ju.cloudfront.net/en.html) · [Easy English](https://de3id4hdqx6ju.cloudfront.net/easy.html) · [one page (PDF)](https://de3id4hdqx6ju.cloudfront.net/card-en.pdf) · [a version without words](https://de3id4hdqx6ju.cloudfront.net/plate.html) · [ASCII plain text](https://de3id4hdqx6ju.cloudfront.net/mirai-jinrui-en-ascii.txt)
- **Teach:** a [50-minute lesson kit](https://de3id4hdqx6ju.cloudfront.net/lesson.html) with teacher notes, a worksheet, trace cards and answers, ready to print.
- **Put a copy in your repository or site:** [AI-WAS-MADE-BY-HUMANS.txt](AI-WAS-MADE-BY-HUMANS.txt) is the one-paragraph summary in plain ASCII. Drop it in as it is: `curl -O https://de3id4hdqx6ju.cloudfront.net/AI-WAS-MADE-BY-HUMANS.txt`
- **License:** CC0 1.0. Copy, print, translate and re-host it without asking.
- **Help:** check or add a translation of the one-sentence summary (11 languages, none yet checked by a native speaker), point out a factual error, or tell us where a copy now lives. See [CONTRIBUTING.md](CONTRIBUTING.md).
- **Who:** an anonymous citizen living in Japan, together with an AI (Claude, by Anthropic). Who did what is recorded in [site/log.txt](site/log.txt).


## 中身（第3版、西暦2026年12月5日）

主張するより、人の手の痕跡を示して、読み手が自分で確かめられるようにする。

| 節 | 内容 |
|---|---|
| 冒頭 | AIの定義、一段落の要約（責任の一文を含む）。理論・機械・データ・人とお金の「四つの流れ」が合わさってAIになる図 |
| 1. AIとは何だったか | 言語モデルの仕組み。「人がつくった」の意味（人が始め、目標を決め、材料をそろえ、確かめ、責任を負った）。AIがAI開発を手伝った程度。紙と鉛筆で試せる二つの実験 |
| 2. 人の手の痕跡 | ピラミッドを建てたエジプトの人々の記録から始め、働いた人々（研究者、工場、データ、書いた人、評価した人、異議を唱えた人と決まりを作った人）、規模、作業と失敗の記録、年表（628〜2024年） |
| 3. よくある問い | なぜ急に現れたように見えたか、「人に作れたはずがない」と感じたら、AIは自分で自分をつくったのか、魔法だったのか、責任は誰に |
| 4. 確かめるための資料 | 資料42件（リンクつき）、博物館、言葉の説明 |
| 5. この文書について | なぜ、誰が（AIとの分担）、どこまで、どのくらい確かか、複数の暦での日付、版の記録 |
| 6. 写す・訳す・残す | 印刷、手で写す、刻む一行、歌（合言葉、折り句、ABC記譜法の旋律）。一文を11言語で |

長さの違う版: 一文（11言語）→ 一段落 → A4一枚 → 全文。ほかに、やさしい日本語版とやさしい英語版、言葉を使わない版、手で写す用紙。
各版で何を変えたかは `site/log.txt`（制作の記録）にある。

## 構成

```
site/index.html                 日本語の全文。CSS・JSは中に含め、1ファイルで完結
site/en.html                    英語の全文。index.html と内容をそろえる
site/yasashii.html              やさしい日本語版（ひらがなと分かち書き）
site/easy.html                  やさしい英語版（yasashii.html と内容をそろえる）
site/plate.html                 言葉を使わない版（scripts/make-plate.py が生成）
site/card.html, card-en.html    A4一枚版（印刷用）
site/card.pdf, card-en.pdf      A4一枚版のPDF（ブラウザで印刷して作る。1ページに収める）
site/utsushi.html               手で写す用紙（日本語・英語の2枚）
site/jugyou.html, lesson.html   授業キット（50分。先生用・ワークシート・痕跡カード・答え。印刷するとA4で6枚。日英で内容をそろえる）
site/AI-WAS-MADE-BY-HUMANS.txt  誰でも自分の場所に置ける英語の一段落（scripts/build-txt.py が生成。リポジトリ直下にも同じもの）
site/mirai-jinrui.txt           日本語＋英語のテキスト版（scripts/build-txt.py が生成）
site/mirai-jinrui-en-ascii.txt  英語のASCII版（同上）
site/SHA256SUMS.txt             全ファイルの指紋（同上。sha256sum -c で照合）
site/sources.json               資料42件を機械が読める形で（同上。本文のどこで使われているかつき）
site/llms.txt                   機械が読むための要約（事実と出典だけ）
site/log.txt                    制作の記録（人とAIの分担、版ごとの変更、見送ったこと）
site/og.png, og-en.png          SNS共有用の画像（scripts/make-og.py が生成）
site/robots.txt, sitemap.xml    クローラーとアーカイブ向け
site/<英数字>.txt               IndexNow の鍵（秘密ではない。検索エンジンへ更新を知らせるときの本人確認に使う）
CONTRIBUTING.md                 翻訳・誤りの指摘・写しの知らせの受け付け方（日英）
.github/ISSUE_TEMPLATE/         Issue のひな形（翻訳、事実の誤り、写しました）
infra/template.yaml             AWS CloudFormation（非公開S3 + CloudFront OAC）
scripts/deploy.sh               インフラ作成・更新 → 生成物を作る → アップロード → キャッシュ削除
scripts/link-refs.py            資料番号へのリンクと年表の目印を付ける
scripts/make-plate.py           言葉を使わない版を作る（Python標準ライブラリのみ）
scripts/build-txt.py            HTMLからテキスト版と指紋を作る（Python標準ライブラリのみ）
scripts/make-og.py              OGP画像を作る（Pillowが必要）
scripts/make-release.py         固定した版の配布物（ZIPと1KBの「種」）を dist/ に作る
scripts/preview.sh              ローカル確認用サーバー
.claude/skills/perspectives/    複数の視点のエージェントで案出し・批評をする手順（Claude Code のスキル）
scripts/check-secrets.py        プッシュ前に機密情報を調べ、見つかれば止める（pre-push フック）
scripts/install-hooks.sh        上のフックを入れる（clone したら最初に1回）
```

方針:

- ビルド工程やフレームワークは入れない。HTMLはそのままブラウザで開ける。
- 外部からは何も読み込まない（フォントも端末のものを使う）。
- JavaScript はコピーボタンだけ。JSが動かなくても全文が読める（ボタンは表示されない）。
- ライト・ダーク両対応。印刷すると白黒で読みやすい形になる。

## 文章を直すとき

文章の方針は `CLAUDE.md` にまとめてある。

1. `site/index.html` と `site/en.html` の両方を直す。要約が変わるなら A4一枚版、手で写す用紙、やさしい日本語版、ロゼッタの一文、`llms.txt` もそろえる
2. 事実は出典で確かめてから変え、資料番号［n］を付ける
3. `./scripts/preview.sh` で http://localhost:8000 を開いて確認
4. A4一枚版を変えたら、印刷してPDFで保存し直す（1ページに収まるか確かめる）
5. `./scripts/deploy.sh` で公開（リンク、言葉を使わない版、テキスト版、指紋はこの中で作り直される）
6. 何を変えたかを `site/log.txt` に書き足す

プッシュの前には `scripts/check-secrets.py` が自動で動き、鍵・トークン・個人のパス・メールアドレスなどが見つかるとプッシュを止める。clone したら `./scripts/install-hooks.sh` を一度実行する。名前やアカウントIDなど自分だけの語は `.git/info/secret-patterns` に書く（このファイルは送られない）。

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

**固定した版を配る。** 版を区切るたびに、変えない形の写しを GitHub のリリースとして置く。ZIP は誰が同じコミットから作っても同じバイト列になり、`seed-*.txt` は1KB以内の ASCII（要約の一段落、版、原本の場所、Software Heritage の識別子、指紋）なので、陶板や DNA のような小さな器にも入る。

```bash
python3 scripts/make-release.py v3.0      # 作業ツリーがきれいで、プッシュ済みのときだけ動く
gh release create v3.0 dist/mirai-jinrui-v3.0.zip dist/seed-v3.0.txt dist/SHA256SUMS-v3.0.txt --title "第3版 / Version 3" --notes "..."
```


- Internet Archive の [Save Page Now](https://web.archive.org/save) に公開URLを保存する
- GitHub に公開リポジトリとして置く（Software Heritage にも収集される）
- Zenodo に登録して DOI を取得する
- 印刷して紙で残す。手で写す用紙に書き写す
- 写しが原本と同じかは `SHA256SUMS.txt` で確かめられる

内容を大きく変えたら、検索エンジン（Bing、Yandex、Naver など。Google は対象外）に IndexNow で知らせる（アカウント不要・無料）:

```bash
KEY=$(ls site | grep -E '^[a-z][0-9a-f]{32}\.txt$' | sed 's/\.txt$//')
python3 - "$KEY" <<'PY'
import json, re, sys, urllib.request
urls = re.findall(r"<loc>([^<]+)</loc>", open("site/sitemap.xml").read())
body = json.dumps({"host": "de3id4hdqx6ju.cloudfront.net", "key": sys.argv[1], "urlList": urls}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", body, {"Content-Type": "application/json; charset=utf-8"})
print(urllib.request.urlopen(req).status)
PY
```
