import random
import string
import tkinter as tk
from tkinter import messagebox, filedialog

def gerar_senha(tamanho, maiusculas, minusculas, numeros, simbolos):
    caracteres = ""
    if maiusculas: caracteres += string.ascii_uppercase
    if minusculas: caracteres += string.ascii_lowercase
    if numeros: caracteres += string.digits
    if simbolos: caracteres += "!@#$%^&*()-_=+[]{}|;:,.<>?/"

    if not caracteres:
        return None

    senha = []
    if maiusculas: senha.append(random.choice(string.ascii_uppercase))
    if minusculas: senha.append(random.choice(string.ascii_lowercase))
    if numeros: senha.append(random.choice(string.digits))
    if simbolos: senha.append(random.choice("!@#$%^&*()-_=+[]{}|;:,.<>?/"))

    senha += random.choices(caracteres, k=tamanho-len(senha))
    random.shuffle(senha)
    return ''.join(senha)

def gerar_varias_senhas():
    try:
        tamanho = int(tamanho_entry.get())
        quantidade = int(quantidade_entry.get())
    except ValueError:
        messagebox.showerror("Erro", "Digite números válidos, seu bobinho!")
        return

    resultado_text.delete("1.0", tk.END)
    senhas = []
    for _ in range(quantidade):
        senha = gerar_senha(
            tamanho,
            var_maiusculas.get(),
            var_minusculas.get(),
            var_numeros.get(),
            var_simbolos.get()
        )
        if senha:
            senhas.append(senha)
        else:
            messagebox.showwarning("Aviso", "Selecione ao menos um tipo de caractere, bobo!")
            return

    resultado_text.insert(tk.END, '\n'.join(senhas))

def copiar_senhas():
    senhas = resultado_text.get("1.0", tk.END).strip()
    if senhas:
        root.clipboard_clear()
        root.clipboard_append(senhas)
        messagebox.showinfo("Copiado", "Senhas copiadas para a área de transferência!")

def salvar_senhas():
    senhas = resultado_text.get("1.0", tk.END).strip()
    if not senhas:
        messagebox.showwarning("Aviso", "Não há senhas para salvar!")
        return
    caminho = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text Files", "*.txt")])
    if caminho:
        with open(caminho, "w") as f:
            f.write(senhas)
        messagebox.showinfo("Salvo", f"Senhas salvas em {caminho}")

root = tk.Tk()
root.title("Gerador de Senhas Muito zika da Aninha")
root.geometry("500x500")
root.resizable(False, False)

tk.Label(root, text="Tamanho da senha desejado:").pack(pady=5)
tamanho_entry = tk.Entry(root)
tamanho_entry.insert(0, "16")
tamanho_entry.pack()

tk.Label(root, text="Quantidade de senhas:").pack(pady=5)
quantidade_entry = tk.Entry(root)
quantidade_entry.insert(0, "5")
quantidade_entry.pack()

var_maiusculas = tk.BooleanVar(value=True)
var_minusculas = tk.BooleanVar(value=True)
var_numeros = tk.BooleanVar(value=True)
var_simbolos = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Letras Maiúsculas", variable=var_maiusculas).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Letras Minúsculas", variable=var_minusculas).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Números", variable=var_numeros).pack(anchor='w', padx=20)
tk.Checkbutton(root, text="Símbolos", variable=var_simbolos).pack(anchor='w', padx=20)

tk.Button(root, text="Gerar Senhas 🔐", command=gerar_varias_senhas).pack(pady=10)
tk.Button(root, text="Copiar para Área de Transferência 📥", command=copiar_senhas).pack(pady=5)
tk.Button(root, text="Salvar em Arquivo 💾", command=salvar_senhas).pack(pady=5)

resultado_text = tk.Text(root, height=10, width=50, font=("Courier", 12))
resultado_text.pack(pady=10)

root.mainloop()