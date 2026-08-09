# -*- coding: utf-8 -*-
from .tube import Tube

async def setup(bot):
    # DEP-WARN: Bot.add_cog became a coroutine in discord.py 2.0 / Red 3.5.
    await bot.add_cog(Tube(bot))