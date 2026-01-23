import discord
from discord.ext import commands
from database import load_data

class Ranking(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='ranking')
    async def ranking(self, ctx):
        """Mostra o ranking dos maiores mineradores"""
        data = load_data()
        
        if not data:
            await ctx.send('❌ Ainda não há mineradores registrados!')
            return
        
        # Ordena por BTC
        ranking_btc = sorted(data.items(), key=lambda x: x[1]['btc'], reverse=True)[:10]
        
        embed = discord.Embed(
            title='🏆 Ranking de Mineradores',
            description='Top 10 maiores mineradores de Bitcoin',
            color=discord.Color.gold()
        )
        
        for i, (user_id, user_data) in enumerate(ranking_btc, 1):
            try:
                user = await self.bot.fetch_user(int(user_id))
                nome = user.name
            except:
                nome = f'Usuário {user_id}'
            
            medalha = '🥇' if i == 1 else '🥈' if i == 2 else '🥉' if i == 3 else f'**{i}.**'
            
            embed.add_field(
                name=f'{medalha} {nome}',
                value=f'₿ {user_data["btc"]:.8f} BTC\n🏆 {user_data["blocos_encontrados"]} blocos\n🎮 {len(user_data["gpus"])} GPUs',
                inline=False
            )
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Ranking(bot))