# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: SekaiYoneya
# Original source: https://github.com/SekaiYoneya/modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.
# @Sekai_Yoneya

from .. import loader, utils 
import re 
from asyncio import sleep 
 
@loader.tds 
class DelTmMod(loader.Module): 
    strings = {"name": "Delete timer"} 
        "Удаляет сообщение через указанное время"
    @loader.owner 
    async def deltmcmd(self, m): 
        ".deltm <реплай> <секунды>" 
        reply = await m.get_reply_message() 
        if not reply: 
            return await m.edit("reply to message...") 
        a = re.compile(r"^\d+$") 
        t = utils.get_args_raw(m) 
        if a.match(t): 
            await m.delete() 
            await sleep(int(t)) 
            await reply.delete() 
        else: 
            await m.edit("shit...") 
            return
