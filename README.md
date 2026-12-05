# 未来の人類へ

「AIは、人間がつくりました」というメッセージを未来の人類に残すための静的サイトです。
遠い未来に「当時の人類にAIが作れたはずがない、宇宙人が置いていったのだ」と誤解されないよう、
AI誕生までの年表と、作り直すための順番を記録しています。

本文は CC0（パブリックドメイン）です。

## 構成

```
site/index.html       サイト本体（1ファイル完結。外部読み込みは Google Fonts のみ）
infra/template.yaml   AWS CloudFormation（非公開S3 + CloudFront OAC）
scripts/deploy.sh     インフラ作成・更新 → アップロード → キャッシュ削除
scripts/preview.sh    ローカル確認用サーバー
CLAUDE.md             Claude Code 向けの引き継ぎメモ
```

## WSL での準備

```bash
# Windows側(/mnt/c)ではなくWSLのホームに展開すると速く、改行や権限のトラブルも起きにくい
cd ~
unzip /mnt/c/Users/<あなたのユーザー名>/Downloads/mirai-jinrui.zip
cd mirai-jinrui
chmod +x scripts/*.sh
git init && git add . && git commit -m "Initial commit"
```

必要なもの: AWS CLI v2、Python 3（プレビュー用）

```bash
aws --version
aws configure          # または aws configure sso
aws sts get-caller-identity   # 正しいアカウントか確認
```

## ローカルで確認

```bash
./scripts/preview.sh   # http://localhost:8000
```

## AWS に公開

```bash
./scripts/deploy.sh
```

- 初回は CloudFront の作成に数分〜15分ほどかかります。
- 最後に表示される `https://xxxx.cloudfront.net` が公開URLです。
- 2回目以降は `site/` を編集して同じコマンドを実行するだけです。
- スタック名とリージョンは環境変数で変更できます:
  `STACK_NAME=my-site AWS_REGION=us-east-1 ./scripts/deploy.sh`

費用の目安: S3 と CloudFront はアクセスが少なければ月数十円程度、無料利用枠内に収まることも多いです。

## 独自ドメインを使う場合（任意）

1. Route 53 などでドメインを用意
2. **us-east-1** の ACM で証明書を発行
3. `infra/template.yaml` の Distribution に `Aliases` と `ViewerCertificate` を追加
4. Route 53 に CloudFront への ALIAS レコードを作成

## 削除

```bash
aws cloudformation delete-stack --stack-name mirai-jinrui-site
```

S3バケットは誤削除防止のため `Retain` になっています。不要なら中身を空にしてから手動で削除してください。

## 長く残すために

公開後は、AWSだけに頼らず複数の場所に置くのがおすすめです。

- Internet Archive の [Save Page Now](https://web.archive.org/save) に公開URLを保存
- GitHub に公開リポジトリとして置く（Software Heritage にも収集される）
- Zenodo に登録して DOI を取得
