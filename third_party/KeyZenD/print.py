# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader, utils
from asyncio import sleep
@loader.tds
class PrintMod(loader.Module):
	"""Аналог модуля typewriter"""
	strings = {"name": "print"}
	@loader.owner
	async def printcmd(self, message):
		""".print <text or reply>"""
		text = utils.get_args_raw(message)
		if not text:
			reply = await message.get_reply_message()
			if not reply or not reply.message:
				await message.edit("<b>Текста нет!</b>")
				return
			text = reply.message
		out = ""
		for ch in text:
			out += ch
			if ch not in [" ", "\n"]:
				await message.edit(out+"\u2060")
				await sleep(0.3)
			