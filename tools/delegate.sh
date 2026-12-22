#!/bin/bash
# 用法：bash tools/delegate.sh <kind> <model> <role> <prompt-file> [timeout-sec]
#   kind：codex（Sol gpt-6.2-sol、Astra gpt-6.3-astra）或 claude（Opus claude-opus-5-5、Fable claude-fable-5-2）
# 從 nsysu_math_b/tools/delegate.sh 複製：cwd 改為本 repo、加 --trust-own-cwd、可指定模型。
# Codex 第一次送任務時可能跳出 hooks 審核畫面並吃掉任務：只按 esc（絕不按 trust all），再重送同一份任務。
# 最後一行輸出是 herdr_delegate 的結果 JSON；完成後用 herdr_delegate.py close <job_id> 關 pane。
set -u
D=~/.codex/skills/claude-codex-collab/scripts/herdr_delegate.py
kind=$1; model=$2; role=$3; pf=$4; to=${5:-10800}
out=$(python3 $D start --kind "$kind" --model "$model" --role "$role" --write --trust-own-cwd --cwd /home/phonchi/graduate_cs11 2>&1)
echo "$out"
job=$(echo "$out" | grep -o '"job_id": "[^"]*"' | head -1 | cut -d'"' -f4)
pane=$(echo "$out" | grep -o '"pane_id": "[^"]*"' | head -1 | cut -d'"' -f4)
[ -n "$job" ] && [ -n "$pane" ] || { echo "start failed"; exit 1; }
clear_hooks() {
  for i in $(seq 1 15); do
    scr=$(herdr agent read "$pane" --source visible --lines 40 2>/dev/null)
    if echo "$scr" | grep -q "esc close"; then herdr agent send-keys "$pane" esc >/dev/null; sleep 2; continue; fi
    echo "$scr" | grep -q "Ask Codex" && return 0
    sleep 2
  done
}
# 啟動對話框：本 repo 的 folder-trust 一律接受（是我們自己建的資料夾）；Claude 要求把 / 加入工作目錄時一律拒絕（預設 No）。
startup() {
  for i in $(seq 1 10); do
    scr=$(herdr agent read "$pane" --source visible --lines 40 2>/dev/null)
    if echo "$scr" | grep -q "Trust this folder?" && echo "$scr" | grep -q "/home/phonchi/graduate_cs11"; then
      # 新版對話框預設游標在「No, exit」：先移到「Yes, I trust this folder」再確認
      if echo "$scr" | grep -q "❯ No, exit"; then herdr agent send-keys "$pane" down >/dev/null; sleep 1; fi
      herdr agent send-keys "$pane" enter >/dev/null; sleep 4; continue; fi
    if echo "$scr" | grep -q "Accessing workspace" && echo "$scr" | grep -q "/home/phonchi/graduate_cs11" && echo "$scr" | grep -q "❯ No, exit"; then herdr agent send-keys "$pane" down >/dev/null; sleep 1; herdr agent send-keys "$pane" enter >/dev/null; sleep 4; continue; fi
    if echo "$scr" | grep -q "Adding a new directory" && echo "$scr" | grep -q "❯ No, start without it"; then herdr agent send-keys "$pane" enter >/dev/null; sleep 4; continue; fi
    st=$(herdr agent list 2>/dev/null | python3 -c "import json,sys;print(next((a['agent_status'] for a in json.load(sys.stdin)['result']['agents'] if a['pane_id']=='$pane'),'?'))")
    [ "$st" = idle ] || [ "$st" = done ] && return 0
    sleep 3
  done
}
startup
[ "$kind" = codex ] && clear_hooks
for attempt in 1 2 3 4; do
  res=$(python3 $D prompt --prompt-file "$pf" --timeout-seconds "$to" "$job" 2>&1)
  scr=$(herdr agent read "$pane" --source visible --lines 40 2>/dev/null)
  if [ "$kind" = codex ] && echo "$res" | grep -q '"status": "result_incomplete"\|still working on a previous turn'; then
    if echo "$scr" | grep -q "esc close" || echo "$scr" | grep -q "Context 100% left"; then
      echo "[delegate] 任務沒送進去，清畫面後重送（第 $attempt 次）"; sleep 5; clear_hooks; continue
    fi
  fi
  break
done
echo "$res"
