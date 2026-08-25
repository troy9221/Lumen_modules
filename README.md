# Lumen_modules

Коллекция модулей для [Lumen](https://github.com/troy9221/Lumen).

В репозитории только **отобранный набор**: свои модули и сторонние, которыми реально пользуются каждый день. Рейд, флуд, стилеры, доксинг и дубли ядра не входят.

Установка в Lumen:

```
.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/<файл>.py
```

## Свои модули

| Модуль | Описание | Установка |
|--------|----------|-----------|
| [**Quotes**](README_MODULES/README_quotes.md) | Цитаты из сообщений — реальные и фейковые | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/quotes.py` |
| [**Leave**](README_MODULES/README_leave.md) | Выход из группы/канала с прощальным сообщением | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/leave.py` |
| [**PMLog**](README_MODULES/README_pmlog.md) | Логирование личных сообщений в форум-чат | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/pmlog.py` |
| [**Sing**](README_MODULES/README_sing.md) | Народные песни текстом — правит одно сообщение строка за строкой | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/sing.py` |

Для Quotes нужен `Pillow`.

## Лучшие сторонние

Лежат в [`featured/`](featured/). Авторы исходников указаны в шапке каждого файла.

| Модуль | Автор | Для чего | Установка |
|--------|-------|----------|-----------|
| **AFK** | amreVault | Автоответ в ЛС и на упоминания | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/afk.py` |
| **QuickTools** | sqlmerr | ID чата/юзера, ссылки, кнопки | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/quicktools.py` |
| **Purge** | amreVault | Удалить свои сообщения пачкой | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/purge.py` |
| **Notes** | amreVault | Заметки по тегу | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/notes.py` |
| **Keyword** | hikariatama | Фильтры и автоответы | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/keyword.py` |
| **Scheduler** | amreVault | Отложенная отправка | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/scheduler.py` |
| **Silent** | amreVault | Выполнить команду и спрятать её | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/silent.py` |
| **PMBL** | hikariatama | Защита лички от незнакомцев | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/pmbl.py` |
| **UserInfo** | hikariatama | Карточка пользователя | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/userinfo.py` |
| **Todo** | hikariatama | Список задач | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/todo.py` |
| **Translate** | firedragoq | Перевод Google без ключа | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/translate.py` |
| **Weather** | firedragoq | Погода (wttr.in) | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/weather.py` |
| **OCR** | firedragoq | Текст с картинки | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/ocr.py` |
| **QR** | firedragoq | QR-код | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/qr.py` |
| **Reminder** | firedragoq | Напоминания | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/reminder.py` |
| **Downloader** | firedragoq | YouTube / TikTok / Instagram (`yt-dlp`) | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/downloader.py` |
| **Carbon** | firedragoq | Картинка из кода | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/carbon.py` |
| **Speedtest** | firedragoq | Скорость сети | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/speedtest.py` |
| **Whois** | firedragoq | WHOIS домена | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/whois.py` |
| **Shorten** | firedragoq | Короткие ссылки | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/shorten.py` |
| **AntiChannel** | firedragoq | Антиканал в группах | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/antichannel.py` |
| **ServerInfo** | hikariatama | Система, на которой крутится юзербот | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/serverinfo.py` |
| **Web2file** | hikariatama | Скачать ссылку как файл | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/web2file.py` |
| **AutoForward** | sqlmerr | Пересылка из каналов | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/autoforward.py` |
| **Currency** | sqlmerr | Курсы валют | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/currency.py` |
| **AccountTime** | vsecoder | Дата регистрации аккаунта | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/accounttime.py` |
| **GitHub** | N3rcy | Профиль и репозиторий | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/github.py` |
| **Wikipedia** | KorenbZla | Поиск в Википедии | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/wikipedia.py` |
| **Wakatime** | fajox1 | Статистика кодинга | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/wakatime.py` |
| **CheckHost** | fajox1 | Пинг хоста с разных стран | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/checkhost.py` |
| **Telegraph** | fajox1 | Статьи telegra.ph | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/telegraph.py` |
| **Welcome** | GeekTG | Приветствие в чате | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/welcome.py` |
| **InstSave** | AmoreForever | Instagram без водяного знака | `.dlmod https://raw.githubusercontent.com/troy9221/Lumen_modules/main/featured/instsave.py` |

Часть модулей тянет пакеты из `# requires:` (`aiohttp`, `yt-dlp`, `wikipedia`, `numpy` и т.д.) — поставь их в том же Python, где крутится Lumen.

## Лицензия

GNU GPLv3 — см. [LICENSE](LICENSE). Сторонние файлы остаются под лицензией и копирайтом исходных авторов.

## Автор

- Telegram: [@LebedKA_SYS](https://t.me/LebedKA_SYS)
- Lumen: [troy9221/Lumen](https://github.com/troy9221/Lumen)
