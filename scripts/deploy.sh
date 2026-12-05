#!/usr/bin/env bash
# インフラ（S3 + CloudFront）を作成・更新し、site/ の中身をアップロードする
set -euo pipefail

STACK="${STACK_NAME:-mirai-jinrui-site}"
REGION="${AWS_REGION:-ap-northeast-1}"
cd "$(dirname "$0")/.."

echo "==> CloudFormation stack: $STACK ($REGION)"
aws cloudformation deploy \
  --stack-name "$STACK" \
  --template-file infra/template.yaml \
  --region "$REGION" \
  --no-fail-on-empty-changeset

out() {
  aws cloudformation describe-stacks --stack-name "$STACK" --region "$REGION" \
    --query "Stacks[0].Outputs[?OutputKey=='$1'].OutputValue" --output text
}
BUCKET="$(out BucketName)"
DIST="$(out DistributionId)"
URL="$(out SiteURL)"

echo "==> Build generated files (links, plate, text versions, fingerprints)"
python3 scripts/link-refs.py
python3 scripts/make-plate.py
python3 scripts/build-txt.py   # 最後に実行する（SHA256SUMS.txt は他のファイルが出そろってから作る）

echo "==> Upload site/ to s3://$BUCKET"
aws s3 sync site/ "s3://$BUCKET/" --delete --region "$REGION" \
  --exclude "*.txt" --cache-control "public,max-age=300"
# 文字化けを防ぐため、テキストは文字コードを明示して上げる
aws s3 cp site/ "s3://$BUCKET/" --recursive --region "$REGION" \
  --exclude "*" --include "*.txt" \
  --content-type "text/plain; charset=utf-8" --cache-control "public,max-age=300"

echo "==> Invalidate CloudFront cache"
aws cloudfront create-invalidation --distribution-id "$DIST" --paths "/*" \
  --query "Invalidation.Id" --output text

echo "==> Done: $URL"
