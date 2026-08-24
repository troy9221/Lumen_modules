# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader, utils
from asyncio import sleep
from telethon.tl.functions.channels import LeaveChannelRequest
@loader.tds
class LeaveMod(loader.Module):
	strings = {"name": "Just leave"}
	@loader.sudo
	async def leavecmd(self, message):
		""".leave"""
		if not message.chat:
			await message.edit("<b>Дурка блять</b>")
			return
		text = utils.get_args_raw(message)
		if not text:
			text = "До связи."
		if text.lower() == "del":
			await message.delete()
		else:
			await message.edit(f"<b>{text}</b>")
		await sleep(1)
		await message.client(LeaveChannelRequest(message.chat_id))
		
		