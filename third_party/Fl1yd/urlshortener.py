# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: Fl1yd
# Original source: https://github.com/Fl1yd/FTG-Modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
import os
from .. import loader, utils


def register(cb):
	cb(URLShortenerMod())
	
class URLShortenerMod(loader.Module):
	"""Сократитель ссылок"""
	strings = {'name': 'URLShortener'}

	async def lgtcmd(self, message):
		"""Сократить ссылку с помощью сервиса verylegit.link"""
		args = utils.get_args_raw(message)
		if not args: return await message.edit("Нет аргументов.")
		link = os.popen(f"curl verylegit.link/sketchify -d long_url={args}").read()
		await message.edit(f"Ссылка:\n> {link}") 