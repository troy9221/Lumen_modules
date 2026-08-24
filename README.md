# Lumen_modules

Коллекция модулей для [Lumen](https://github.com/troy9221/Lumen).

Здесь два слоя:

1. **Свои модули** в корне — порт [hikka_modules](https://github.com/troy9221/hikka_modules).
2. **Сторонние порты** в [`third_party/`](third_party/) — модули разных авторов для Hikka и Heroku, механически переписанные под Lumen (`scope: lumen_only` / `lumen_min 0.2.0`). Импорты `hikkatl` / `herokutl` / `from .. import loader, utils` работают через шимы Lumen.

Это **выборка из публичных репозиториев** (в первую очередь [Limoka](https://github.com/MuRuLOSE/limoka) и отдельные коллекции Heroku), а не весь интернет модулей. Рейд, флуд, стилеры сессий, доксинг и лишние eval/terminal не переносились — список в [SKIPPED.md](SKIPPED.md).

Полный каталог: [CATALOG.md](CATALOG.md). Источники авторов: [SOURCES.md](SOURCES.md).

## Свои модули

| Модуль | Было | Описание | Установка |
|--------|------|----------|-----------|
| [**Quotes**](README_MODULES/README_quotes.md) | `fq.py` | Цитаты из сообщений — реальные и фейковые | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/quotes.py` |
| [**Leave**](README_MODULES/README_leave.md) | `leave.py` | Выход из группы/канала с прощальным сообщением | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/leave.py` |
| [**PMLog**](README_MODULES/README_pmlog.md) | `lebedka_pmlog.py` | Логирование личных сообщений в форум-чат | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/pmlog.py` |

Для Quotes нужен пакет `Pillow` (`pip install Pillow`).

## Сторонние модули

Сейчас в дереве **1077** файлов от **50** авторов. Установка по raw-ссылке:

```
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/third_party/<author>/<file>.py
```

Примеры:

```
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/third_party/sqlmerr/quicktools.py
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/third_party/firedragoq/DragoAFK.py
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/third_party/N3rcy/ocr.py
```

Не каждый модуль заведётся с первого раза: часть завязана на inline-бота, внешние API, `requires:`-пакеты или старые FTG-хуки. Если нужен конкретный автор или репозиторий, которого здесь нет — напиши, добавим.

## Лицензия

GNU GPLv3 — см. [LICENSE](LICENSE).

Сторонние модули остаются под лицензией и копирайтом исходных авторов. В каждом файле в `third_party/` есть заголовок с исходным репозиторием.

## Автор

- Telegram: [@LebedKA_SYS](https://t.me/LebedKA_SYS)
- Lumen: [troy9221/Lumen](https://github.com/troy9221/Lumen)
- Исходники Hikka: [troy9221/hikka_modules](https://github.com/troy9221/hikka_modules)
