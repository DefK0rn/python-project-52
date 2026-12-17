#!/usr/bin/env bash
# скачиваем uv
curl -LsSf https://astral.sh/uv/install.sh | sh
source $HOME/.local/bin/env

# установка зависимостей, сборка статики, миграции
make install && make build-css && make collectstatic && make migrate