# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader, utils
import io
	
@loader.tds
class MTFMod(loader.Module):
	"""send Message as file"""
	strings = {'name': 'MessageToFile'}

	async def mtfcmd(self, message):
		""".mtf <reply to text>"""
		reply = await message.get_reply_message()
		if not reply or not reply.message:
			await message.edit("<b>Reply to text!</b>")
			return 
		text = bytes(reply.raw_text, "utf8")
		fname = utils.get_args_raw(message) or str(message.id+reply.id)+".txt"
		file = io.BytesIO(text)
		file.name = fname
		file.seek(0)
		await reply.reply(file=file)
		await message.delete()
		
	async def ftmcmd(self, message):
		""".ftm <reply to file>"""
		reply = await message.get_reply_message()
		if not reply or not reply.file:
			await message.edit("<b>Reply to file!</b>")
			return 
		text = await reply.download_media(bytes)
		text = str(text, "utf8")
		if utils.get_args(message):
			text = f"<code>{text}</code>"
		await utils.answer(message, utils.escape_html(text))