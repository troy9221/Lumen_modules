# Quotes

Модуль Lumen для цитат из сообщений — реальных и фейковых.

Основан на «SQuotes» и API [LyoSU/quote-api](https://github.com/LyoSU/quote-api). Раньше файл назывался `fq.py` (YG Quotes).

## Установка

```
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/quotes.py
```

Нужен `Pillow`: `pip install Pillow`

## Команды

### `.q` — обычные цитаты

| Пример | Описание |
|--------|----------|
| `.q` | Одно сообщение из реплая |
| `.q 2` | Два сообщения подряд |
| `.q 3 #2d2d2d` | Три сообщения на тёмном фоне |
| `.q pink` | Фон по имени цвета |

### `.fq` — фейковые цитаты

| Пример | Описание |
|--------|----------|
| `.fq <@/ID> <текст>` | Цитата от пользователя |
| `.fq <reply> <текст>` | Цитата от автора реплая |
| `.fq <@/ID> <текст> -r <@/ID> <текст>` | С ответом |
| `.fq user1 текст; user2 текст` | Несколько сообщений |

## Конфигурация

| Параметр | По умолчанию | Описание |
|----------|--------------|----------|
| `type` | `quote` | `quote` или `stories` |
| `bg_color` | `#162330` | Цвет фона |
| `width` | `512` | Ширина (px) |
| `height` | `768` | Высота (px) |
| `scale` | `2` | Масштаб 1–3 |
| `emoji_brand` | `apple` | Стиль эмодзи |
| `max_messages` | `15` | Максимум сообщений |
| `endpoint` | `https://kok.gay/gayotes/generate` | URL API |
| `proxy` | `""` | HTTP-прокси |

## Автор

- Telegram: [@LebedKA_SYS](https://t.me/LebedKA_SYS)
- Meta developer: `@yg_modules`
