# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: MuRuLOSE
# Original source: https://github.com/MuRuLOSE
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from hikkatl.types import Message
from .. import loader, utils
import asyncio

"""
    ███    ███ ██    ██ ██████  ██    ██ ██       ██████  ███████ ███████
    ████  ████ ██    ██ ██   ██ ██    ██ ██      ██    ██ ██      ██  
    ██ ████ ██ ██    ██ ██████  ██    ██ ██      ██    ██ ███████ █████
    ██  ██  ██ ██    ██ ██   ██ ██    ██ ██      ██    ██      ██ ██  
    ██      ██  ██████  ██   ██  ██████  ███████  ██████  ███████ ███████ 


    Timer
    📜 Licensed under the GNU AGPLv3	
"""

# meta desc: desc
# meta developer: @BruhHikkaModules


@loader.tds
class timer(loader.Module):
    """Модуль который запускает таймер до события"""

    strings = {"name": "timer"}

    @loader.command()
    async def start_timer(self, message: Message):
        """[Таймер на секунды] [Текст напоминания] - Запустить таймер (Сообщения будет отправляться инлайн ботом с вашим упоминанием)"""
        args = utils.get_args_raw(message)

        msg = " ".join(args.split()[1:])
        time = int(args.split(" ", 2)[0])
        await utils.answer(message, "Таймер поставлен")
        await asyncio.sleep(time)
        for _ in range(10):
            me = await self.client.get_me()
            await self.inline.bot.send_message(self.tg_id, f"@{me.username} {msg}")
