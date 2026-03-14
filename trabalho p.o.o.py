import tkinter as tk
from tkinter import ttk, messagebox
from crud import *
from database import criar_banco
import tkinter as tk
from tkinter import ttk, messagebox
from crud import *
from database import criar_banco


class LocadoraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Locadora de Veículos")
        self.root.geometry("800x600")

        # Criar banco de dados
        criar_banco()

        # Notebook para abas
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        # Criar as abas
        self.criar_aba_clientes()
        self.criar_aba_veiculos()
        self.criar_aba_locacoes()

    def criar_aba_clientes(self):
        # Frame para clientes
        self.frame_clientes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_clientes, text="Clientes")

        # Formulário de cliente
        ttk.Label(self.frame_clientes, text="Nome:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_nome = ttk.Entry(self.frame_clientes, width=30)
        self.entry_nome.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.frame_clientes, text="CPF:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_cpf = ttk.Entry(self.frame_clientes, width=30)
        self.entry_cpf.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.frame_clientes, text="Telefone:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_telefone = ttk.Entry(self.frame_clientes, width=30)
        self.entry_telefone.grid(row=2, column=1, padx=5, pady=5)

        # Botões
        ttk.Button(self.frame_clientes, text="Adicionar Cliente",
                   command=self.adicionar_cliente).grid(row=3, column=0, padx=5, pady=10)
        ttk.Button(self.frame_clientes, text="Atualizar Cliente",
                   command=self.atualizar_cliente).grid(row=3, column=1, padx=5, pady=10)

        # Lista de clientes
        self.tree_clientes = ttk.Treeview(self.frame_clientes, columns=('ID', 'Nome', 'CPF', 'Telefone'),
                                          show='headings')
        self.tree_clientes.heading('ID', text='ID')
        self.tree_clientes.heading('Nome', text='Nome')
        self.tree_clientes.heading('CPF', text='CPF')
        self.tree_clientes.heading('Telefone', text='Telefone')
        self.tree_clientes.grid(row=4, column=0, columnspan=3, padx=5, pady=5, sticky='nsew')

        # Botão deletar
        ttk.Button(self.frame_clientes, text="Deletar Cliente Selecionado",
                   command=self.deletar_cliente).grid(row=5, column=0, columnspan=2, pady=10)

        # Carregar clientes
        self.carregar_clientes()

    def criar_aba_veiculos(self):
        # Frame para veículos
        self.frame_veiculos = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_veiculos, text="Veículos")

        # Formulário de veículo
        ttk.Label(self.frame_veiculos, text="Modelo:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.entry_modelo = ttk.Entry(self.frame_veiculos, width=30)
        self.entry_modelo.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.frame_veiculos, text="Marca:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.entry_marca = ttk.Entry(self.frame_veiculos, width=30)
        self.entry_marca.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.frame_veiculos, text="Preço/Dia:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_preco = ttk.Entry(self.frame_veiculos, width=30)
        self.entry_preco.grid(row=2, column=1, padx=5, pady=5)

        # Botões
        ttk.Button(self.frame_veiculos, text="Adicionar Veículo",
                   command=self.adicionar_veiculo).grid(row=3, column=0, padx=5, pady=10)
        ttk.Button(self.frame_veiculos, text="Atualizar Veículo",
                   command=self.atualizar_veiculo).grid(row=3, column=1, padx=5, pady=10)

        # Lista de veículos
        self.tree_veiculos = ttk.Treeview(self.frame_veiculos,
                                          columns=('ID', 'Modelo', 'Marca', 'Preço/Dia', 'Disponível'), show='headings')
        self.tree_veiculos.heading('ID', text='ID')
        self.tree_veiculos.heading('Modelo', text='Modelo')
        self.tree_veiculos.heading('Marca', text='Marca')
        self.tree_veiculos.heading('Preço/Dia', text='Preço/Dia')
        self.tree_veiculos.heading('Disponível', text='Disponível')
        self.tree_veiculos.grid(row=4, column=0, columnspan=3, padx=5, pady=5, sticky='nsew')

        # Botão deletar
        ttk.Button(self.frame_veiculos, text="Deletar Veículo Selecionado",
                   command=self.deletar_veiculo).grid(row=5, column=0, columnspan=2, pady=10)

        # Carregar veículos
        self.carregar_veiculos()

    def criar_aba_locacoes(self):
        # Frame para locações
        self.frame_locacoes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_locacoes, text="Locações")

        # Formulário de locação
        ttk.Label(self.frame_locacoes, text="Cliente:").grid(row=0, column=0, padx=5, pady=5, sticky='w')
        self.combo_cliente = ttk.Combobox(self.frame_locacoes, width=27)
        self.combo_cliente.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(self.frame_locacoes, text="Veículo:").grid(row=1, column=0, padx=5, pady=5, sticky='w')
        self.combo_veiculo = ttk.Combobox(self.frame_locacoes, width=27)
        self.combo_veiculo.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(self.frame_locacoes, text="Dias:").grid(row=2, column=0, padx=5, pady=5, sticky='w')
        self.entry_dias = ttk.Entry(self.frame_locacoes, width=30)
        self.entry_dias.grid(row=2, column=1, padx=5, pady=5)

        # Botões
        ttk.Button(self.frame_locacoes, text="Realizar Locação",
                   command=self.realizar_locacao).grid(row=3, column=0, padx=5, pady=10)
        ttk.Button(self.frame_locacoes, text="Finalizar Locação",
                   command=self.finalizar_locacao).grid(row=3, column=1, padx=5, pady=10)

        # Lista de locações
        self.tree_locacoes = ttk.Treeview(self.frame_locacoes,
                                          columns=('ID', 'Cliente', 'Veículo', 'Dias', 'Valor Total'), show='headings')
        self.tree_locacoes.heading('ID', text='ID')
        self.tree_locacoes.heading('Cliente', text='Cliente')
        self.tree_locacoes.heading('Veículo', text='Veículo')
        self.tree_locacoes.heading('Dias', text='Dias')
        self.tree_locacoes.heading('Valor Total', text='Valor Total')
        self.tree_locacoes.grid(row=4, column=0, columnspan=3, padx=5, pady=5, sticky='nsew')

        # Carregar comboboxes e locações
        self.carregar_comboboxes()
        self.carregar_locacoes()

    # Métodos para Clientes
    def carregar_clientes(self):
        for item in self.tree_clientes.get_children():
            self.tree_clientes.delete(item)

        clientes = listar_clientes()
        for cliente in clientes:
            self.tree_clientes.insert('', 'end', values=(cliente.id, cliente.nome, cliente.cpf, cliente.telefone))

    def adicionar_cliente(self):
        nome = self.entry_nome.get()
        cpf = self.entry_cpf.get()
        telefone = self.entry_telefone.get()

        if nome and cpf and telefone:
            adicionar_cliente(nome, cpf, telefone)
            self.carregar_clientes()
            self.limpar_campos_cliente()
            messagebox.showinfo("Sucesso", "Cliente adicionado com sucesso!")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    def atualizar_cliente(self):
        selected = self.tree_clientes.selection()
        if selected:
            item = self.tree_clientes.item(selected[0])
            id_cliente = item['values'][0]

            nome = self.entry_nome.get()
            cpf = self.entry_cpf.get()
            telefone = self.entry_telefone.get()

            if nome and cpf and telefone:
                atualizar_cliente(id_cliente, nome, cpf, telefone)
                self.carregar_clientes()
                self.limpar_campos_cliente()
                messagebox.showinfo("Sucesso", "Cliente atualizado com sucesso!")
            else:
                messagebox.showerror("Erro", "Preencha todos os campos!")
        else:
            messagebox.showerror("Erro", "Selecione um cliente para atualizar!")

    def deletar_cliente(self):
        selected = self.tree_clientes.selection()
        if selected:
            item = self.tree_clientes.item(selected[0])
            id_cliente = item['values'][0]

            if messagebox.askyesno("Confirmar", "Deseja realmente deletar este cliente?"):
                deletar_cliente(id_cliente)
                self.carregar_clientes()
                messagebox.showinfo("Sucesso", "Cliente deletado com sucesso!")
        else:
            messagebox.showerror("Erro", "Selecione um cliente para deletar!")

    def limpar_campos_cliente(self):
        self.entry_nome.delete(0, 'end')
        self.entry_cpf.delete(0, 'end')
        self.entry_telefone.delete(0, 'end')

    # Métodos para Veículos
    def carregar_veiculos(self):
        for item in self.tree_veiculos.get_children():
            self.tree_veiculos.delete(item)

        veiculos = listar_veiculos()
        for veiculo in veiculos:
            self.tree_veiculos.insert('', 'end', values=(
                veiculo.id, veiculo.modelo, veiculo.marca,
                f"R$ {veiculo.preco_dia:.2f}", veiculo.disponivel
            ))

    def adicionar_veiculo(self):
        modelo = self.entry_modelo.get()
        marca = self.entry_marca.get()
        preco_dia = self.entry_preco.get()

        if modelo and marca and preco_dia:
            try:
                preco_dia = float(preco_dia)
                adicionar_veiculo(modelo, marca, preco_dia)
                self.carregar_veiculos()
                self.limpar_campos_veiculo()
                messagebox.showinfo("Sucesso", "Veículo adicionado com sucesso!")
            except ValueError:
                messagebox.showerror("Erro", "Preço/dia deve ser um número!")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    def atualizar_veiculo(self):
        selected = self.tree_veiculos.selection()
        if selected:
            item = self.tree_veiculos.item(selected[0])
            id_veiculo = item['values'][0]

            modelo = self.entry_modelo.get()
            marca = self.entry_marca.get()
            preco_dia = self.entry_preco.get()

            if modelo and marca and preco_dia:
                try:
                    preco_dia = float(preco_dia)
                    disponivel = item['values'][4]  # Mantém o status atual
                    atualizar_veiculo(id_veiculo, modelo, marca, preco_dia, disponivel)
                    self.carregar_veiculos()
                    self.limpar_campos_veiculo()
                    messagebox.showinfo("Sucesso", "Veículo atualizado com sucesso!")
                except ValueError:
                    messagebox.showerror("Erro", "Preço/dia deve ser um número!")
            else:
                messagebox.showerror("Erro", "Preencha todos os campos!")
        else:
            messagebox.showerror("Erro", "Selecione um veículo para atualizar!")

    def deletar_veiculo(self):
        selected = self.tree_veiculos.selection()
        if selected:
            item = self.tree_veiculos.item(selected[0])
            id_veiculo = item['values'][0]

            if messagebox.askyesno("Confirmar", "Deseja realmente deletar este veículo?"):
                deletar_veiculo(id_veiculo)
                self.carregar_veiculos()
                messagebox.showinfo("Sucesso", "Veículo deletado com sucesso!")
        else:
            messagebox.showerror("Erro", "Selecione um veículo para deletar!")

    def limpar_campos_veiculo(self):
        self.entry_modelo.delete(0, 'end')
        self.entry_marca.delete(0, 'end')
        self.entry_preco.delete(0, 'end')

    # Métodos para Locações
    def carregar_comboboxes(self):
        # Carregar clientes no combobox
        clientes = listar_clientes()
        self.combo_cliente['values'] = [f"{c.id} - {c.nome}" for c in clientes]

        # Carregar veículos disponíveis no combobox
        veiculos = listar_veiculos()
        veiculos_disponiveis = [v for v in veiculos if v.disponivel == "Sim"]
        self.combo_veiculo['values'] = [f"{v.id} - {v.marca} {v.modelo}" for v in veiculos_disponiveis]

    def carregar_locacoes(self):
        for item in self.tree_locacoes.get_children():
            self.tree_locacoes.delete(item)

        locacoes = listar_locacoes()
        for locacao in locacoes:
            cliente = next((c for c in listar_clientes() if c.id == locacao.cliente_id), None)
            veiculo = next((v for v in listar_veiculos() if v.id == locacao.veiculo_id), None)

            if cliente and veiculo:
                self.tree_locacoes.insert('', 'end', values=(
                    locacao.id, cliente.nome, f"{veiculo.marca} {veiculo.modelo}",
                    locacao.dias, f"R$ {locacao.valor_total:.2f}"
                ))

    def realizar_locacao(self):
        cliente_str = self.combo_cliente.get()
        veiculo_str = self.combo_veiculo.get()
        dias = self.entry_dias.get()

        if cliente_str and veiculo_str and dias:
            try:
                cliente_id = int(cliente_str.split(' - ')[0])
                veiculo_id = int(veiculo_str.split(' - ')[0])
                dias = int(dias)

                if adicionar_locacao(cliente_id, veiculo_id, dias):
                    self.carregar_locacoes()
                    self.carregar_veiculos()
                    self.carregar_comboboxes()
                    self.limpar_campos_locacao()
                    messagebox.showinfo("Sucesso", "Locação realizada com sucesso!")
                else:
                    messagebox.showerror("Erro", "Veículo não disponível para locação!")
            except (ValueError, IndexError):
                messagebox.showerror("Erro", "Selecione cliente e veículo válidos!")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos!")

    def finalizar_locacao(self):
        selected = self.tree_locacoes.selection()
        if selected:
            item = self.tree_locacoes.item(selected[0])
            id_locacao = item['values'][0]

            if messagebox.askyesno("Confirmar", "Deseja finalizar esta locação?"):
                if finalizar_locacao(id_locacao):
                    self.carregar_locacoes()
                    self.carregar_veiculos()
                    self.carregar_comboboxes()
                    messagebox.showinfo("Sucesso", "Locação finalizada com sucesso!")
                else:
                    messagebox.showerror("Erro", "Erro ao finalizar locação!")
        else:
            messagebox.showerror("Erro", "Selecione uma locação para finalizar!")

    def limpar_campos_locacao(self):
        self.combo_cliente.set('')
        self.combo_veiculo.set('')
        self.entry_dias.delete(0, 'end')


# Executar a aplicação
if __name__ == "__main__":
    root = tk.Tk()
    app = LocadoraApp(root)
    root.mainloop()