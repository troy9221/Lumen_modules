# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: Ruslan-Isaev
# Original source: https://github.com/Ruslan-Isaev
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
# meta developer: @RUIS_VlP
# requires: pyfiglet

import random
from telethon import functions
from telethon.tl.types import Message
from .. import loader, utils
import pyfiglet

@loader.tds
class FigletMod(loader.Module):
    """Длинные слова лучше переносить на другую строчку. Пример:
`.figlet Hello
World!`
Если написать в одну строчку, то слово не уместится в одно сообщение """

    strings = {
        "name": "Figlet",
    }

    def init(self):
        self.name = self.strings["name"]

    @loader.command()
    async def figlet(self, message: Message):
        """<text> - делает текст большим"""
        mtext = message.text[8:]
        ftext = pyfiglet.figlet_format(mtext)
        await utils.answer(message, f"<code>⁣{ftext}</code>")
