TOKEN = 'YOUR TOKEN'
COMMAND_PREFIX = '?'
DATA_FILE = 'users_data.json'

# Dados das GPUs
GPUS = {
    'RTX 2060': {
        'preco': 800,
        'hashrate': 30,
        'vida_util': 5000,
        'btc_hora': 0.00001
    },
    'RTX 3060': {
        'preco': 1500,
        'hashrate': 45,
        'vida_util': 7000,
        'btc_hora': 0.000015
    },
    'RTX 3070': {
        'preco': 2500,
        'hashrate': 60,
        'vida_util': 9000,
        'btc_hora': 0.00002
    },
    'RTX 3090': {
        'preco': 5000,
        'hashrate': 120,
        'vida_util': 12000,
        'btc_hora': 0.00004
    },
    'RTX 4060': {
        'preco': 2000,
        'hashrate': 50,
        'vida_util': 10000,
        'btc_hora': 0.000018
    },
    'RTX 4070': {
        'preco': 3500,
        'hashrate': 75,
        'vida_util': 13000,
        'btc_hora': 0.000025
    },
    'RTX 4080': {
        'preco': 6500,
        'hashrate': 150,
        'vida_util': 16000,
        'btc_hora': 0.00005
    },
    'RTX 4090': {
        'preco': 10000,
        'hashrate': 200,
        'vida_util': 20000,
        'btc_hora': 0.00007
    },
    'RTX 5070': {
        'preco': 4000,
        'hashrate': 90,
        'vida_util': 15000,
        'btc_hora': 0.00003
    },
    'RTX 5080': {
        'preco': 7500,
        'hashrate': 180,
        'vida_util': 18000,
        'btc_hora': 0.00006
    },
    'RTX 5090': {
        'preco': 12000,
        'hashrate': 250,
        'vida_util': 25000,
        'btc_hora': 0.0001
    },
}

# GPUs AMD e NVIDIA Tesla (mineração)
GPUS.update({
    'RX 580': {
        'preco': 500,
        'hashrate': 30,
        'vida_util': 2000,
        'btc_hora': 0.000002
    },
    'RX 6600': {
        'preco': 1500,
        'hashrate': 55,
        'vida_util': 3000,
        'btc_hora': 0.000004
    },
    'Tesla K80': {
        'preco': 2500,
        'hashrate': 60,
        'vida_util': 4000,
        'btc_hora': 0.000005
    },
    'Tesla P40': {
        'preco': 6000,
        'hashrate': 75,
        'vida_util': 6000,
        'btc_hora': 0.000007
    }
})

# Configurações de trabalho
COOLDOWN_TRABALHO = 300  # 20 minutos em segundos

# Sistema de probabilidade para ganhos no trabalho
CHANCES_GANHO = [
    (5, 35),    # 35% de chance de ganhar 5 reais
    (10, 25),   # 25% de chance de ganhar 10 reais
    (15, 20),   # 20% de chance de ganhar 15 reais
    (20, 12),   # 12% de chance de ganhar 20 reais
    (25, 5),    # 5% de chance de ganhar 25 reais
    (30, 3),    # 3% de chance de ganhar 30 reais
]

# Configurações de atividades ilegais (apenas RP/simulação)
PRECO_CC = 5
COOLDOWN_TRAFICO = 1200
GANHO_TRAFICO = 5000

# Sistema de probabilidade para CC clonado
CHANCES_CC = [
    (200, 30),
    (500, 25),
    (1000, 20),
    (2000, 13),
    (5000, 8),
    (10000, 4),
]

GPU_MULTIPLICADOR = 20
BTC_POR_REAL = 1 / 400_000  # conversão BTC → reais

ASICS = {
    "Antminer S9": {
        "preco": 10000,
        "btc_min": 0.00015,
        "vida_util": 15000
    },
    "Antminer S17": {
        "preco": 25000,
        "btc_min": 0.00035,
        "vida_util": 20000
    },
    "Antminer S19": {
        "preco": 50000,
        "btc_min": 0.0007,
        "vida_util": 25000
    },
    "Antminer S19 Pro": {
        "preco": 80000,
        "btc_min": 0.0011,
        "vida_util": 30000
    },
    "ASIC Farm": {
        "preco": 250000,
        "btc_min": 0.01075,  # ≈ R$4300/min em BTC
        "vida_util": 50000
    }
}

