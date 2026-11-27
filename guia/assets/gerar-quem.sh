#!/usr/bin/env bash
# Gera as 3 fotos de perfil do guia (Codex image_gen, assinatura), 3:2, sem texto.
set -u
cd "$(dirname "$0")"
declare -A P=(
 [quem-operador]="a person in their 40s at a home office desk at night, two laptop screens side by side, one screen with warm amber glow and one with cool blue glow, relaxed confident expression, coffee mug"
 [quem-gestor]="a small business manager in a modern office comparing two printed reports side by side at a table, thoughtful expression, warm desk lamp light"
 [quem-criador]="a young developer building a web app, laptop showing a colorful kanban board interface without readable text, sticky notes on the wall, focused"
)
for n in "${!P[@]}"; do
  [ -s "$n.jpg" ] && continue
  prompt="Use the image_gen tool to create ONE photorealistic image, 3:2 landscape, cinematic, dark background with amber accents and neutral natural skin tones (no yellow cast), NO text, NO letters, NO logos anywhere: ${P[$n]}. Save it as $PWD/$n.png and reply only with the path."
  timeout 600 codex exec --skip-git-repo-check --dangerously-bypass-approvals-and-sandbox "$prompt" < /dev/null > "$n.codex.log" 2>&1
  if [ ! -s "$n.png" ]; then f=$(ls -t ~/.codex*/generated_images/*/*.png 2>/dev/null | head -1); [ -n "$f" ] && cp "$f" "$n.png"; fi
  [ -s "$n.png" ] && ffmpeg -loglevel error -y -i "$n.png" -vf scale=760:-2 -q:v 4 "$n.jpg" && rm -f "$n.png" "$n.codex.log" && echo "ok $n" || echo "FALHOU $n (ver $n.codex.log)"
done
[ -s hero.jpg ] || ffmpeg -loglevel error -y -i hero.png -vf scale=1100:-2 -q:v 4 hero.jpg
