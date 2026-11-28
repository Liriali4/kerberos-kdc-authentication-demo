from cryptography.fernet import Fernet
from datetime import datetime
import json, base64

cifrar = lambda k, d: k.encrypt(json.dumps(d).encode())
decifrar = lambda k, t: json.loads(k.decrypt(t if isinstance(t, bytes) else t.encode()).decode())
chave_senha = lambda s, u: Fernet(base64.urlsafe_b64encode((s + u).ljust(32, "0").encode()[:32]))

class KDC:
    def __init__(self):
        self.users, self.servicos, self.chave_tgs = {}, {}, Fernet(Fernet.generate_key())

    def login_as(self, user, senha):
        if self.users.get(user) != senha: raise ValueError("Senha inválida")
        k_tgs = Fernet.generate_key().decode()
        tgt = cifrar(self.chave_tgs, {"user": user, "k_tgs": k_tgs}).decode()
        return cifrar(chave_senha(senha, user), {"k_tgs": k_tgs, "tgt": tgt})

    def pedir_tgs(self, tgt, auth, servico):
        d_tgt = decifrar(self.chave_tgs, tgt)
        k_tgs = Fernet(d_tgt["k_tgs"].encode())
        if decifrar(k_tgs, auth)["user"] != d_tgt["user"]: raise ValueError("Inválido")
        k_srv = Fernet.generate_key().decode()
        ticket = cifrar(self.servicos[servico], {"user": d_tgt["user"], "k_srv": k_srv}).decode()
        return cifrar(k_tgs, {"k_srv": k_srv, "ticket": ticket})

# --- DEMONSTRAÇÃO ---
kdc = KDC()
kdc.users["joana"] = "senha123"
kdc.servicos["impressora"] = Fernet(Fernet.generate_key())

# 1. AS-REQ / AS-REP (Login e obtenção do TGT)
dados_as = decifrar(chave_senha("senha123", "joana"), kdc.login_as("joana", "senha123"))
k_tgs = Fernet(dados_as["k_tgs"].encode())
print("[1] AS-REP: Login feito! TGT recebido.")

# 2. TGS-REQ / TGS-REP (Troca do TGT pelo Ticket da impressora)
auth_tgs = cifrar(k_tgs, {"user": "joana", "hora": datetime.now().isoformat()})
dados_tgs = decifrar(k_tgs, kdc.pedir_tgs(dados_as["tgt"], auth_tgs, "impressora"))
print("[2] TGS-REP: Ticket da impressora emitido.")

# 3. AP-REQ / AP-REP (Impressora valida o Ticket)
d_ticket = decifrar(kdc.servicos["impressora"], dados_tgs["ticket"])
auth_srv = cifrar(Fernet(d_ticket["k_srv"].encode()), {"user": "joana"})
if decifrar(Fernet(d_ticket["k_srv"].encode()), auth_srv)["user"] == d_ticket["user"]:
    print(f"[3] AP-REP: Acesso autorizado para '{d_ticket['user']}' na impressora!")
