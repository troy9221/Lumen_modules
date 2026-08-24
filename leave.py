from asyncio import sleep

from telethon.tl.functions.channels import LeaveChannelRequest

from .. import loader, utils


@loader.tds
class LeaveMod(loader.Module):
    """Быстрый выход из группы или канала."""

    strings = {"name": "Leave"}

    @loader.command()
    async def leavecmd(self, message):
        """[текст или del] — выйти из чата"""
        if not message.chat:
            await utils.answer(message, "<i>Команда работает только в группе или канале</i>")
            return
        client = message.client
        chat_id = message.chat_id
        text = utils.get_args_raw(message)
        if not text:
            text = "До связи."
        if text.lower() == "del":
            await message.delete()
        else:
            await utils.answer(message, f"<b>{utils.escape_html(text)}</b>")
        await sleep(1)
        await client(LeaveChannelRequest(chat_id))
