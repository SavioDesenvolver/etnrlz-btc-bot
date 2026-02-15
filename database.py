import json
import os
from config import DATA_FILE

# Cache global em memória
_cache = None
_dirty = False

# =========================
# INICIALIZAÇÃO
# =========================
def init_database():
    """Inicializa o banco de dados e carrega o cache"""
    global _cache, _dirty
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump({}, f, indent=4)
        _cache = {}
        _dirty = False
        print('✅ Database criado e cache inicializado')
    else:
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                _cache = json.load(f)
            _dirty = False
            print('✅ Database carregado para o cache')
        except (json.JSONDecodeError, FileNotFoundError):
            _cache = {}
            _dirty = False
            print('⚠️ Erro ao carregar database, cache resetado')

# =========================
# LOAD / SAVE
# =========================
def load_data():
    """Retorna os dados do cache. Se o cache estiver vazio, tenta carregar do disco."""
    global _cache
    if _cache is None:
        init_database()
    return _cache

def save_data(data=None, force=False):
    """
    Atualiza o cache e marca como sujo. 
    Se force=True, salva imediatamente no disco.
    """
    global _cache, _dirty
    if data is not None:
        _cache = data
        _dirty = True
    
    if force:
        _force_save()

def _force_save():
    """Escreve o cache no disco obrigatoriamente"""
    global _cache, _dirty
    if _cache is None:
        return

    try:
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(_cache, f, indent=4, ensure_ascii=False)
        _dirty = False
    except Exception as e:
        print(f"❌ Erro ao salvar banco de dados: {e}")

def periodic_save():
    """Salva no disco apenas se houver alterações (dirty)"""
    global _dirty
    if _dirty:
        _force_save()
        print("💾 Database salvo periodicamente")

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
    """Obtém dados de um usuário específico do cache"""
    data = load_data()
    user_id = str(user_id)
    changed = False

    if user_id not in data:
        data[user_id] = criar_usuario_padrao()
        changed = True
    else:
        # garante campos novos em usuários antigos
        usuario = data[user_id]
        padrao = criar_usuario_padrao()

        for chave, valor in padrao.items():
            if chave not in usuario:
                usuario[chave] = valor
                changed = True

    if changed:
        save_data()
    
    return data[user_id]

# =========================
# SALVAR USUÁRIO (2 NOMES)
# =========================
def update_user_data(user_id, user_data):
    """Atualiza os dados do usuário no cache e marca para salvar"""
    data = load_data()
    data[str(user_id)] = user_data
    save_data(data)

def save_user_data(user_id, user_data):
    """Nome novo (comandos recentes)"""
    update_user_data(user_id, user_data)
