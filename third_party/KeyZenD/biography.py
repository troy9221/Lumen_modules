# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: KeyZenD
# Original source: https://github.com/KeyZenD/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
# requires: pydub
from pydub import AudioSegment
from .. import loader, utils
from telethon import types
import io
import requests

biography = requests.get("https://raw.githubusercontent.com/KeyZenD/l/master/biography.mp3").content

class BiographyMod(loader.Module):
    """Биография"""
    strings = {'name': 'Биография'}
    
    
    async def biographycmd(self, message):
        """.biography <reply to voice>
            Наложение реплайнутого войса на минус кровостока
        """
        reply = await message.get_reply_message()
        if not reply or not reply.file or not reply.file.mime_type.startswith("audio"):
            return await message.edit("<b>Reply to audio.</b>")
        await message.edit("<b>Biography...</b>")
        voice = io.BytesIO()
        await reply.download_media(voice)
        voice.seek(0)
        voice = AudioSegment.from_file(voice)
        biogr = io.BytesIO(biography)
        vol = utils.get_args_raw(message)
        if vol and  vol.isdigit():
            vol = 100-int(vol)
        else:
            vol = 20
        biogr.seek(0)
        biogr = AudioSegment.from_file(biogr)[0:len(voice)]-vol
        out = biogr.overlay(voice, position=0)
        output = io.BytesIO()
        output.name="biography.ogg"
        out.export(output, format="ogg", bitrate="64k", codec="libopus")
        output.seek(0)
        await message.client.send_file(message.to_id, output, reply_to=reply.id, voice_note=True, duration=len(out)/1000)
        await message.delete()
