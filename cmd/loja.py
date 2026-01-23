import discord
from discord.ext import commands
from config import GPUS

class Loja(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='loja')
    async def loja(self, ctx):
        """Mostra a loja de GPUs"""
        embed = discord.Embed(
            title='🛒 Loja de GPUs',
            description='Compre placas de vídeo para minerar Bitcoin!',
            color=discord.Color.blue()
        )
        
        for nome, info in GPUS.items():
            embed.add_field(
                name=f'{nome}',
                value=f'💵 R$ {info["preco"]}\n'
                      f'⚡ {info["hashrate"]} MH/s\n'
                      f'🔧 Vida: {info["vida_util"]}h\n'
                      f'₿ {info["btc_hora"]}/h',
                inline=True
            )
        
        embed.set_footer(text='Use !comprar <nome da GPU> para comprar')
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Loja(bot))