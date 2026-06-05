import qrcode
import interface_Qr_code as itf
from pathlib import Path

def criar():
# Criar url, salvar e guardar arquivo
    url = itf.entrada_url.get()
    nome = itf.entrada_nome.get()
    caminho = Path.home() / 'Downloads' / f'{nome}.png'
    qr = qrcode.make(url)
    qr.save(f'{caminho}')

# Apagar Entery
    itf.entrada_nome.delete(0, 'end')
    itf.entrada_url.delete(0, 'end')

# Avisar que o arquivo foi criado com sucesso
    itf.txt1.config(text=f'Arquivo "{nome}.png" criado com sucesso na pasta "Downloads"!')