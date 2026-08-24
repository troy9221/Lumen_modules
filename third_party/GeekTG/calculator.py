# -*- coding: utf-8 -*-
# Ported for Lumen: https://github.com/troy9221/Lumen
# Original author path: GeekTG
# Original source: https://github.com/GeekTG/FTG-Modules
# Mechanical port: Hikka/Heroku scope tags remapped; hikkatl/herokutl resolve via Lumen shims.

# Module author: @GovnoCodules

from .. import loader, utils


@loader.tds
class CalculatorMod(loader.Module):
    """Calculator module"""

    strings = {"name": "Calculator"}

    async def calccmd(self, message):
        """.calc 2 * 2"""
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
            answer = f"<b>{question}=</b><code>{e}</code>"
        await utils.answer(message, answer)
