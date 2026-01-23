import discord
from discord.ext import commands

ASICS = {
    "s19": {
        "nome": "Antminer S19",
        "preco": 10_000,
        "btc_min": 0.00043,
        "vida": 20000
    },
    "s21": {
        "nome": "Antminer S21",
        "preco": 25_000,
        "btc_min": 0.001075,
        "vida": 30000
    },
    "s21pro": {
        "nome": "Antminer S21 Pro",
        "preco": 60_000,
        "btc_min": 0.00258,
        "vida": 40000
    },
    "hydro": {
        "nome": "Antminer Hydro",
        "preco": 120_000,
        "btc_min": 0.00516,
        "vida": 60000
    },
    "farm": {
        "nome": "ASIC Farm",
        "preco": 250_000,
        "btc_min": 0.01075,
        "vida": 100000
    }
}

class ASIC(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name="asic")
    async def asic(self, ctx):
        embed = discord.Embed(
            title="🏭 Loja de ASICs",
            description="Mineração profissional de Bitcoin",
            color=discord.Color.gold()
        )

        for k, a in ASICS.items():
            embed.add_field(
                name=f"{a['nome']} (`{k}`)",
                value=(
                    f"💵 R$ {a['preco']:,}\n"
                    f"₿ {a['btc_min']} BTC / min\n"
                    f"🔧 Vida: {a['vida']}h"
                ),
                inline=False
            )

        embed.set_footer(text="Use ?comprarasic <modelo>")
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(ASIC(bot))
