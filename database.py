import json
from config import DATA_FILE

# =========================
# INICIALIZAÇÃO
# =========================
def init_database():
    """Inicializa o banco de dados"""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            json.load(f)
        print('✅ Database carregado')
    except FileNotFoundError:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, indent=4)
        print('✅ Database criado')

# =========================
# LOAD / SAVE
# =========================
def load_data():
    """Carrega todos os dados"""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save_data(data):
    """Salva todos os dados"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

# =========================
# USUÁRIO
# =========================
def criar_usuario_padrao():
    return {
        # economia
        'reais': 0,
        'btc': 0.0,

        # mineração
        'gpus': [],
        'blocos_encontrados': 0,

        # trabalho
        'ultimo_trabalho': 0,
        'total_entregas': 0,

        # crime
        'total_cc': 0,
        'ultimo_trafico': 0,
        'total_trafico': 0,
        'prisao': 0,

        # lazer
        'carros': [],
        'mansoes': []
    }

def get_user_data(user_id):
    """Obtém dados de um usuário específico"""
    data = load_data()
    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = criar_usuario_padrao()
        save_data(data)
    else:
        # garante campos novos em usuários antigos
        usuario = data[user_id]
        padrao = criar_usuario_padrao()

        for chave, valor in padrao.items():
            if chave not in usuario:
                usuario[chave] = valor

        data[user_id] = usuario
        save_data(data)

    return data[user_id]

# =========================
# SALVAR USUÁRIO (2 NOMES)
# =========================
def update_user_data(user_id, user_data):
    """Compatibilidade com comandos antigos"""
    data = load_data()
    data[str(user_id)] = user_data
    save_data(data)

def save_user_data(user_id, user_data):
    """Nome novo (comandos recentes)"""
    update_user_data(user_id, user_data)
