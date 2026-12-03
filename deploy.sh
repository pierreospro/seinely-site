#!/usr/bin/env bash
# Rebuild the site and publish dist/ to the `main` branch of the GitHub repo
# that GitHub Pages serves. Usage: ./deploy.sh
set -euo pipefail
cd "$(dirname "$0")"

REPO="https://github.com/pierreospro/seinely-site.git"
NAME="Pierre Quillet"
EMAIL="pierre.os.pro@gmail.com"

echo "→ build"
python3 build.py >/dev/null

echo "→ stage"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone -q --depth 1 -b main "$REPO" "$tmp"
find "$tmp" -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +
cp -r dist/. "$tmp"/

cd "$tmp"
git add -A
if git diff --cached --quiet; then
  echo "→ nothing changed, no deploy"
  exit 0
fi
git -c user.name="$NAME" -c user.email="$EMAIL" commit -qm "Deploy $(date -u +%Y-%m-%dT%H:%MZ)"
git push -q origin main
echo "→ pushed to main; GitHub Pages rebuilds in ~30-60 s"
echo "  verify: curl -sI https://seinely.com/ | head -3"
