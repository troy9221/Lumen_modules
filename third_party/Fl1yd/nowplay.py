# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: Fl1yd
# Original source: https://github.com/Fl1yd/FTG-Modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader, utils


def register(cb):
    cb(NowPlayMod())

class NowPlayMod(loader.Module):
    """Что сейчас играет."""
    strings = {'name': 'NowPlay'}

    async def npcmd(self, message):
        """Скидывает то, что сейчас играет."""
        await message.edit('Минуточку...')
        np = await message.client.inline_query('nowplaybot', '')
        await message.client.send_file(message.to_id, np[0].result.document)
        await message.delete()