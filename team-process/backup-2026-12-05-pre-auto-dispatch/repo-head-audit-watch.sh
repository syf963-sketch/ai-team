#!/usr/bin/env bash
set -euo pipefail
source "$HATCH_HOOK_RUNTIME"

# Event-driven replacement for pilot-flow-watch-5min + board-audit-fix-10min
# (Audit #6 item 6, user approved 2026-12-05). Zero-token condition script:
# polls both repos' HEAD read-only; wakes the reconciliation agent only when
# a HEAD actually moved versus the recorded state.

STATE_FILE="$HOME/hooks/state/repo-head-audit-watch.json"
DRY="${HATCH_HOOK_DRY_RUN:-0}"
HELPER="$HOME/workspace/custom-connectors/custom.github-pat-stock/bin/github_pat_stock.py"

mkdir -p "$(dirname "$STATE_FILE")"

fetch_ai_team() {
  timeout 30 git ls-remote https://github.com/syf963-sketch/ai-team.git HEAD 2>/dev/null \
    | awk 'NR==1{print $1}' || true
}

fetch_stock_sim() {
  timeout 60 python3 "$HELPER" commits --owner syf963-sketch --name stock-sim --limit 1 2>/dev/null \
    | jq -r '.commits[0].sha // empty' 2>/dev/null || true
}

ai_head="$(fetch_ai_team)"
stock_head="$(fetch_stock_sim)"

if [[ -z "$ai_head" || -z "$stock_head" ]]; then
  log "head fetch inconclusive" "$(jq -n --arg ai "$ai_head" --arg stock "$stock_head" '{ai_team:$ai, stock_sim:$stock}')"
  silent "head fetch inconclusive" '{}'
  exit 0
fi

if [[ ! -f "$STATE_FILE" ]]; then
  if [[ "$DRY" != "1" ]]; then
    jq -n --arg ai "$ai_head" --arg stock "$stock_head" \
      '{ai_team:$ai, stock_sim:$stock}' > "$STATE_FILE"
  fi
  silent "state initialized" "$(jq -n --arg ai "$ai_head" --arg stock "$stock_head" '{ai_team:$ai, stock_sim:$stock}')"
  exit 0
fi

prev_ai="$(jq -r '.ai_team // ""' "$STATE_FILE")"
prev_stock="$(jq -r '.stock_sim // ""' "$STATE_FILE")"

if [[ "$ai_head" == "$prev_ai" && "$stock_head" == "$prev_stock" ]]; then
  silent "no repo head change" '{}'
  exit 0
fi

changed=""
[[ "$ai_head" != "$prev_ai" ]] && changed="ai-team"
if [[ "$stock_head" != "$prev_stock" ]]; then
  [[ -n "$changed" ]] && changed="$changed,"
  changed="${changed}stock-sim"
fi

# Record the new HEADs before waking so later polls do not re-wake for the
# same change while the agent is still working.
if [[ "$DRY" != "1" ]]; then
  jq -n --arg ai "$ai_head" --arg stock "$stock_head" \
    '{ai_team:$ai, stock_sim:$stock}' > "$STATE_FILE"
fi

payload="$(jq -n \
  --arg changed "$changed" \
  --arg prev_ai "$prev_ai" --arg ai "$ai_head" \
  --arg prev_stock "$prev_stock" --arg stock "$stock_head" \
  '{changed_repos:$changed,
    ai_team:{from:$prev_ai, to:$ai},
    stock_sim:{from:$prev_stock, to:$stock}}')"

wake "repo-head-changed" "$payload"
