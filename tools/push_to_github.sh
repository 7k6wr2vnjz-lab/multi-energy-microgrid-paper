#!/usr/bin/env bash
# 一次性授权并上传：gh 登录 → 建 private 仓库 → push main + tags
# 用法: bash tools/push_to_github.sh [仓库名]    默认 multi-energy-microgrid-paper
set -euo pipefail
cd "$(dirname "$0")/.."
REPO_NAME="${1:-multi-energy-microgrid-paper}"

if ! gh auth status --hostname github.com >/dev/null 2>&1; then
  echo "== 未登录 GitHub，开始浏览器授权（device flow）=="
  gh auth login --hostname github.com --git-protocol https --web
fi

gh auth setup-git >/dev/null
OWNER="$(gh api user -q .login)"
echo "GitHub 账号: $OWNER"

if ! gh repo view "$OWNER/$REPO_NAME" >/dev/null 2>&1; then
  gh repo create "$OWNER/$REPO_NAME" --private \
    --description "《面向关键负荷分区保障的互联多能微电网韧性规划》论文版本库：v1–v15 逐版快照与 tag，中英文主稿 + 补充材料"
  echo "已创建私有仓库 $OWNER/$REPO_NAME"
else
  echo "远端仓库已存在: $OWNER/$REPO_NAME"
fi

if git remote get-url origin >/dev/null 2>&1; then
  git remote set-url origin "https://github.com/$OWNER/$REPO_NAME.git"
else
  git remote add origin "https://github.com/$OWNER/$REPO_NAME.git"
fi

git push -u origin main
git push origin --tags
echo "完成: https://github.com/$OWNER/$REPO_NAME"
git ls-remote --heads --tags origin | head -5
