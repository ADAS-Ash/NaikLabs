#!/usr/bin/env bash
# Puts the latest merged NaikLabs projects live from Ash's Mac:
#   1. naiklabs.dev (Cloudflare Pages)
#   2. Parkrun-Pioneer (Cloudflare Worker)
#   3. Gridword and Greengrocer (Docker on this Mac)
#
# Each step stands alone: if one fails, the others still run and the end says so.
# Nothing is deleted. Needs git, Node, Python 3 and Docker, and a Cloudflare sign-in
# (`npx wrangler login` if it asks).
#
#   ./go-live.sh            everything
#   ./go-live.sh site       just one: site, parkrun, gridword or greengrocer

set -uo pipefail
export WRANGLER_HIDE_BANNER=true
WRANGLER="npx --yes wrangler@latest"
GITHUB="${NAIKLABS_GITHUB:-https://github.com/ADAS-Ash}"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
report=""

say() { printf '\n== %s\n' "$1"; }
note() { report="$report
  $1"; }

site() {
  git clone -q --depth 1 "$GITHUB/naiklabs.git" "$work/naiklabs" || return 1
  local project
  project="$($WRANGLER pages project list --json | python3 -c '
import json, sys
text = sys.stdin.read()
for p in json.loads(text[text.index("["):]):
    if "naiklabs.dev" in [d.strip() for d in p["Project Domains"].split(",")]:
        print(p["Project Name"])
        break
')"
  if [ -z "$project" ]; then
    echo "Couldn't find the Pages project that serves naiklabs.dev, so nothing was changed."
    return 1
  fi
  # Publish the site's own files only, from a folder that isn't a git checkout:
  # that makes it a production deploy.
  mkdir "$work/site"
  (cd "$work/naiklabs" && cp -R index.html naiklabs-egg.js favicon.ico favicon.svg \
    apple-touch-icon.png preview.png ./*.gif screens "$work/site/") || return 1
  (cd "$work" && $WRANGLER pages deploy site --project-name "$project" --commit-dirty=true)
}

parkrun() {
  git clone -q --depth 1 "$GITHUB/inaugural-parkrun.git" "$work/parkrun" || return 1
  cd "$work/parkrun" || return 1
  local name
  name="$(sed -n 's/^name = "\(.*\)"/\1/p' wrangler.toml)"
  # Only ever update the Worker that's already live. A second one would send the emails twice.
  if ! $WRANGLER deployments list --name "$name" >/dev/null 2>&1; then
    echo "The live Worker \"$name\" wasn't found in this Cloudflare account, so nothing was changed."
    return 1
  fi
  npm ci --legacy-peer-deps --silent && npm test --silent && $WRANGLER deploy
}

# Updates a Docker project where it already runs: docker_app <compose project>
docker_app() {
  local folder
  folder="$(docker ps -a --filter "label=com.docker.compose.project=$1" \
    --format '{{.Label "com.docker.compose.project.working_dir"}}' | head -n 1)"
  if [ -z "$folder" ] || [ ! -d "$folder" ]; then
    echo "Couldn't find where $1 runs. Is Docker Desktop open?"
    return 1
  fi
  echo "Folder: $folder"
  cd "$folder" || return 1
  if [ -n "$(git status --porcelain --untracked-files=no)" ]; then
    echo "There are unsaved changes in that folder, so it was left alone."
    return 1
  fi
  git checkout -q main && git pull --ff-only && docker compose up -d --build
}

run() {
  say "$1"
  if (shift; "$@"); then note "done    $1"; else note "FAILED  $1"; fi
}

want="${1:-all}"
case "$want" in all | site | parkrun | gridword | greengrocer) ;; *)
  echo "Use: $0 [site|parkrun|gridword|greengrocer]"; exit 2 ;;
esac
if [ "$want" = all ] || [ "$want" = site ]; then run "naiklabs.dev" site; fi
if [ "$want" = all ] || [ "$want" = parkrun ]; then run "Parkrun-Pioneer" parkrun; fi
if [ "$want" = all ] || [ "$want" = gridword ]; then run "Gridword" docker_app crossword-generator; fi
if [ "$want" = all ] || [ "$want" = greengrocer ]; then run "Greengrocer" docker_app meal-planner; fi

printf '\nResult:%s\n' "$report"
case "$report" in *FAILED*) exit 1 ;; esac
