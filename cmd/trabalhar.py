import discord
from discord.ext import commands
import time
import random
from database import get_user_data, update_user_data
from config import COOLDOWN_TRABALHO, CHANCES_GANHO

class Trabalhar(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
    
    @commands.command(name='trabalhar')
    async def trabalhar(self, ctx):
        """Trabalha como entregador do iFood (cooldown: 20min)"""
        user_data = get_user_data(ctx.author.id)
        
        tempo_atual = time.time()
        
        if tempo_atual - user_data['ultimo_trabalho'] < COOLDOWN_TRABALHO:
            tempo_restante = int(COOLDOWN_TRABALHO - (tempo_atual - user_data['ultimo_trabalho']))
            minutos = tempo_restante // 60
            segundos = tempo_restante % 60
            await ctx.send(f'⏰ Você está cansado! Espere mais **{minutos}m {segundos}s** para trabalhar novamente.')
            return
        
        # Sistema de probabilidade para ganhos
        total_peso = sum(peso for _, peso in CHANCES_GANHO)
        escolha = random.randint(1, total_peso)
        
        ganho = 5
        acumulado = 0
        for valor, peso in CHANCES_GANHO:
            acumulado += peso
            if escolha <= acumulado:
                ganho = valor
                break
        
        user_data['reais'] += ganho
        user_data['ultimo_trabalho'] = tempo_atual
        user_data['total_entregas'] += 1
        update_user_data(ctx.author.id, user_data)
        
        embed = discord.Embed(
            title='🛵 Entrega Concluída!',
            description=f'Você completou uma entrega e ganhou **R$ {ganho:.2f}**!',
            color=discord.Color.green()
        )
        embed.add_field(name='💰 Saldo Total', value=f'R$ {user_data["reais"]:.2f}', inline=True)
        embed.add_field(name='📦 Total de Entregas', value=user_data['total_entregas'], inline=True)
        
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Trabalhar(bot))
