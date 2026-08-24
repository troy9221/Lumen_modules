# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: Fl1yd
# Original source: https://github.com/Fl1yd/FTG-Modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader


def register(cb):
    cb(DontWorkMod())

class DontWorkMod(loader.Module):
    """Модуль не работает."""
    strings = {'name': 'Don`t Work'}

    async def dontworkcmd(self, message):
        """Используй .dontwork, чтобы понять, что модуль не работает."""
        dontwork = '<b>Модуль не работает.</b>'
        await message.edit(dontwork)