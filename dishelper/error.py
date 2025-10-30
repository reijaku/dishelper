from datetime import datetime
from disnake import Embed


def make_error_embed(text: str) -> Embed:
    embed = Embed(
        title='Произошла ошибка',
        description=text,
        colour=int('ff0000', 16)
    )
    embed.set_footer(text=datetime.now().strftime('%d.%m.%Y %H:%M'))
    return embed

async def error(inter, text: str, ephemeral: bool = True):
    embed = make_error_embed(text)
    if inter.author.avatar:
        embed.set_thumbnail(url=inter.author.avatar.url)
    return await inter.send(embed=embed, ephemeral=ephemeral)
