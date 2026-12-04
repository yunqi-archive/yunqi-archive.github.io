#!/usr/bin/env bash
set -e

cd "$(dirname "$0")/.."

if [ "$(git branch --show-current)" != "main" ]; then
  echo "Please switch to main before publishing."
  exit 1
fi

echo "Building portfolio..."
npm run build

git add -A

if ! git diff --cached --quiet; then
  git --no-pager diff --cached --stat

  read -r -p "Publish these changes? [y/N] " answer

  if [[ "$answer" != "y" && "$answer" != "Y" ]]; then
    echo "Publication cancelled."
    exit 0
  fi

  git commit -m "${1:-Update portfolio}"
fi

git -c http.version=HTTP/1.1 \
    -c http.postBuffer=10485760 \
    push origin main

echo "Upload complete. Check GitHub Actions for deployment."
echo "https://yunqi-archive.github.io/"
