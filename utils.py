import asyncio
import random
from datetime import datetime
from database import load_data, save_data
from config import GPUS

async def mining_loop(bot):
    """Loop que processa a mineração a cada hora"""
    await bot.wait_until_ready()
    
    while not bot.is_closed():
        data = load_data()
        
        for user_id, user_data in data.items():
            for gpu in user_data['gpus']:
                if gpu['minerando_desde'] is None or gpu['vida_restante'] <= 0:
                    continue
                
                # Calcula tempo desde última atualização
                inicio = datetime.fromisoformat(gpu['minerando_desde'])
                agora = datetime.now()
                horas = (agora - inicio).total_seconds() / 3600
                
                if horas >= 1:
                    gpu_info = GPUS[gpu['nome']]
                    
                    # Ganha BTC base
                    user_data['btc'] += gpu_info['btc_hora']
                    
                    # Chance de encontrar bloco (0.1% por hora)
                    if random.random() < 0.001:
                        user_data['btc'] += 0.001  # Bônus por bloco
                        user_data['blocos_encontrados'] += 1
                    
                    # Reduz vida útil
                    gpu['vida_restante'] -= 1
                    
                    # Reseta timer
                    gpu['minerando_desde'] = agora.isoformat()
        
        save_data(data)
        await asyncio.sleep(3600)  # Espera 1 hora
