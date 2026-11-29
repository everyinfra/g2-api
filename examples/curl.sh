#!/usr/bin/env bash
# G2 API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the G2 API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search slack
#   bash examples/curl.sh profile https://www.g2.com/products/slack/reviews      # 产品页链接 / a product url
#   bash examples/curl.sh reviews https://www.g2.com/products/slack/reviews
#   bash examples/curl.sh alternatives https://www.g2.com/products/slack/reviews
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|reviews|alternatives> <value>"}
value=${2:?"value: a keyword or a product url"}

case "$action" in
  search)                           params="{\"keyword\":\"$value\"}" ;;
  profile | reviews | alternatives) params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, reviews or alternatives)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"g2\",\"action\":\"$action\",\"params\":$params}"
echo
