# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader
class nullMod(loader.Module):
    strings = {"name": "null"}
    async def nullcmd(self, message):
        await message.edit("null")