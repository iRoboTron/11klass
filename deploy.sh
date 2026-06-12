#!/usr/bin/env bash
# Выгрузка тренажёра на поддомен 11.adelfos.ru (тот же сервер, что и adelfos.ru).
# Публикуется ТОЛЬКО содержимое src/ (статика: HTML/CSS/JS/JSON).
#
# Перед первым запуском заполни параметры подключения ниже (или передай переменными
# окружения). Узнать их можно там же, где настроен деплой adelfos.ru.
set -euo pipefail

# --- Параметры подключения (заполнить!) ---
SSH_HOST="${SSH_HOST:-}"                 # напр. user@adelfos.ru  или  алиас из ~/.ssh/config
REMOTE_DIR="${REMOTE_DIR:-domains/11.adelfos.ru/public_html}"  # docroot поддомена
SSH_PORT="${SSH_PORT:-22}"
# ------------------------------------------

SRC_DIR="$(cd "$(dirname "$0")" && pwd)/src/"

if [[ -z "$SSH_HOST" ]]; then
  echo "‼ Не задан SSH_HOST. Открой deploy.sh и впиши хост/путь, либо:"
  echo "   SSH_HOST=user@adelfos.ru REMOTE_DIR=domains/11.adelfos.ru/public_html ./deploy.sh"
  exit 1
fi

echo "→ Деплой $SRC_DIR  ⇒  $SSH_HOST:$REMOTE_DIR  (порт $SSH_PORT)"
rsync -avz --delete \
  -e "ssh -p $SSH_PORT" \
  --exclude '.DS_Store' \
  "$SRC_DIR" \
  "$SSH_HOST:$REMOTE_DIR/"

echo "✓ Готово. Проверь: https://11.adelfos.ru"
