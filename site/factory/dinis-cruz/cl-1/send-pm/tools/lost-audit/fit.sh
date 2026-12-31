#!/bin/bash
# per-file fit of a patch on wt-274: exists / applies / applies with less context
p=$(realpath "$1"); cd /tmp/claude-0/s/394719340526/scratchpad/wt-274
git apply --check "$p" 2>/dev/null && whole=yes || whole=no
git apply --check -C1 "$p" 2>/dev/null && c1=yes || c1=no
echo "whole: $whole  C1: $c1"
for f in $(grep '^+++ ' "$p" | sed 's#^+++ b/##;s#^+++ ##' | sort -u); do
  [ "$f" = /dev/null ] && continue
  e=$([ -e "$f" ] && echo exists || echo new)
  git apply --check --include="$f" "$p" 2>/dev/null && a=applies || { git apply --check -C1 --include="$f" "$p" 2>/dev/null && a=applies-C1 || a=fails; }
  echo "  $f: $e, $a"
done
