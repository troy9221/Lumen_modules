# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
from .. import loader, utils
class КукуляторMod(loader.Module):
	"""Кукулирует вырожения"""
	strings = {'name': 'Кукулятор'}
	
	async def calccmd(self, message):
		""".calc <выражение или реплай на то, что нужно посчитать>
			Кстати:
			** - возвести в степень
			/ - деление
			% - деление по модулю"""
		question = utils.get_args_raw(message)
		reply = await message.get_reply_message()
		if not question:
			if not reply:
				await utils.answer(message, "<b>2+2=5</b>")
				return
			else:
				question = reply.raw_text
		try:
			answer = eval(question)
			answer = f"<b>{question}=</b><code>{answer}</code>"
		except Exception as e:
			answer =  f"<b>{question}=</b><code>{e}</code>"
		await utils.answer(message, answer)
	
