# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: idiotcoders
# Original source: https://github.com/idiotcoders
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
# meta pic: https://static.whypodg.me/mods!irisfarm.png
# meta banner: https://mods.whypodg.me/badges/irisfarm.jpg
# meta developer: @idiotcoders
# scope: lumen_only
# scope: lumen_min 0.2.0


from .. import loader, utils
import asyncio


class IrisfarmMod(loader.Module):
    """Автоматизирует работу с Iris Chat Manager (автоматическая ферма)"""

    strings = {"name": "Irisfarm"}

    async def farmcmd(self, message):
        """Начинает автоматический фарм. """
        self.set("farm", True)
        while self.get("farm"):
            await message.reply("Ферма")
            await asyncio.sleep(14700)

    async def unfarmcmd(self, message):
        """Выключает автоферму."""
        self.set("farm", False)
        await utils.answer(
            message,
            "❗️ <b>Автоферма выключена.</b>",
        )
