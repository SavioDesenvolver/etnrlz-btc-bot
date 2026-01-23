import discord
from discord.ext import commands
from database import load_data, get_user_data

class Perfil(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command(name='perfil')
    async def perfil(self, ctx, membro: discord.Member = None):
        membro = membro or ctx.author

        data = load_data()
        user_data = get_user_data(membro.id)

        # Campos garantidos
        user_data.setdefault('reais', 0)
        user_data.setdefault('btc', 0)
        user_data.setdefault('carros', [])
        user_data.setdefault('casas', [])

        # ===== Ranking Global =====
        ranking_global = sorted(
            data.items(),
            key=lambda x: x[1].get('reais', 0),
            reverse=True
        )

        pos_global = next(
            (i + 1 for i, (uid, _) in enumerate(ranking_global) if uid == str(membro.id)),
            len(ranking_global)
        )

        # ===== Ranking do Servidor =====
        membros_servidor = [m for m in ctx.guild.members if not m.bot]

        ranking_servidor = sorted(
            membros_servidor,
            key=lambda m: data.get(str(m.id), {}).get('reais', 0),
            reverse=True
        )

        pos_servidor = ranking_servidor.index(membro) + 1 if membro in ranking_servidor else len(ranking_servidor)

        # ===== Exibição =====
        carros_txt = ', '.join(user_data['carros']) if user_data['carros'] else 'Nenhum'
        casas_txt = ', '.join(user_data['casas']) if user_data['casas'] else 'Nenhuma'

        embed = discord.Embed(
            title=f'📊 Perfil de {membro.display_name}',
            color=discord.Color.gold()
        )

        embed.set_thumbnail(url=membro.avatar.url if membro.avatar else None)

        embed.add_field(
            name='💰 Dinheiro',
            value=f'R$ {user_data["reais"]:,}'.replace(',', '.'),
            inline=True
        )

        embed.add_field(
            name='₿ Bitcoin',
            value=f'{user_data["btc"]}',
            inline=True
        )

        embed.add_field(
            name='🚗 Carros',
            value=carros_txt,
            inline=False
        )

        embed.add_field(
            name='🏠 Casas / Mansões',
            value=casas_txt,
            inline=False
        )

        embed.add_field(
            name='🏆 Ranking Servidor',
            value=f'{pos_servidor}º de {len(ranking_servidor)}',
            inline=True
        )

        embed.add_field(
            name='🌎 Ranking Global',
            value=f'{pos_global}º de {len(ranking_global)}',
            inline=True
        )

        embed.set_footer(text='✨ Perfil econômico')

        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Perfil(bot))
