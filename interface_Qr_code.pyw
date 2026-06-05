import Logica_programa_QR_code as lc
import tkinter as tk

jan = tk.Tk()
jan.geometry('250x300')
jan.title('Criador de QR Code')

txt1 = tk.Label(jan, text='Criador de QR Code:')
txt1.pack(pady=(20))

txt2 = tk.Label(jan, text='Url:')
txt2.pack()

entrada_url = tk.Entry(jan)
entrada_url.pack()

txt3 = tk.Label(jan, text='Nome do arquivo:')
txt3.pack()

entrada_nome = tk.Entry(jan)
entrada_nome.pack()

botao_gerar = tk.Button(jan, text='Gerar QR Code', command=(lc.criar))
botao_gerar.pack(pady=10)

jan.mainloop()