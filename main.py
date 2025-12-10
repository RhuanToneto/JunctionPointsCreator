import os
import subprocess
import tkinter as tk
from tkinter import filedialog, messagebox

import customtkinter as ctk


# Classe principal que encapsula toda a interface gráfica para criação de Pontos de Junção
class GUI(tk.Tk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.withdraw()
        self.title('Junction Points Creator')
        self.geometry('900x530')
        self.resizable(False, False)
        self.configure(bg='#23272e')
        self._center_window(900, 530)
        self.source_path = tk.StringVar()
        self.destination_path = tk.StringVar()
        self._build_interface()
        self.deiconify()


    # Centraliza a janela na tela com base na resolução atual
    def _center_window(self, width, height):
        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')


    # Constrói a interface: inicializa estilos e cria título, campos e botão
    def _build_interface(self):
        self._init_styles()
        self._create_title()
        self.source_entry = self._create_path_field('Source Folder:', self.source_path, self._select_source)
        self.dest_entry = self._create_path_field('Destination Folder:', self.destination_path, self._select_destination)
        self._create_info_label()
        self._create_action_button()
        self.bind('<Button-1>', self._clear_focus)


    # Inicializa fontes, cores e estilos usados em toda a janela
    def _init_styles(self):
        self.title_font = ('Segoe UI', 30, 'bold')
        self.label_font = ('Segoe UI', 20, 'bold')
        self.entry_font = ('Segoe UI', 17, 'bold')
        self.info_font = ('Segoe UI', 15, 'bold')
        self.button_font = ('Segoe UI', 50, 'bold')
        self.label_fg = '#e0e0e0'
        self.entry_bg = '#23272e'
        self.entry_fg = '#e0e0e0'
        self.button_bg = '#4f8cff'
        self.button_fg = '#ffffff'
        self.accent = '#4f8cff'


    # Cria o título principal da aplicação e a linha separadora abaixo dele
    def _create_title(self):
        tk.Label(self, text='Junction Points Creator', font=self.title_font, bg='#23272e', fg=self.label_fg).pack(pady=(15, 15), fill='x')
        tk.Frame(self, bg='#353942', height=3).pack(fill='x', pady=(0, 15))


    # Gera campo reutilizável com label, entry, botão 'Browse' e bindings de teclado/foco
    def _create_path_field(self, label_text, variable, browse_command):
        frame = tk.Frame(self, bg='#23272e')
        frame.pack(pady=(20, 0), fill='x', padx=40)
        tk.Label(frame, text=label_text, anchor='w', font=self.label_font, bg='#23272e', fg=self.label_fg).pack(anchor='w')
        entry_frame = tk.Frame(frame, bg='#23272e')
        entry_frame.pack(fill='x', pady=(5, 0))
        entry = tk.Entry(entry_frame, textvariable=variable, state='normal', font=self.entry_font, bg=self.entry_bg, fg=self.entry_fg, relief='flat', insertbackground=self.entry_fg, highlightthickness=1, highlightbackground='#353942')
        entry.pack(side='left', fill='x', expand=True)
        entry.bind('<Control-c>', lambda e: entry.event_generate('<<Copy>>'))
        entry.bind('<Control-v>', lambda e: entry.event_generate('<<Paste>>'))
        entry.bind('<Control-x>', lambda e: entry.event_generate('<<Cut>>'))
        entry.bind('<FocusOut>', lambda e: entry.config(insertontime=0))
        entry.bind('<FocusIn>', lambda e: entry.config(insertontime=600))
        ctk.CTkButton(entry_frame, text='Browse', command=browse_command, font=self.label_font, fg_color='#353942', text_color=self.label_fg, hover_color=self.accent, corner_radius=30, width=110, height=36).pack(side='left', padx=(10, 0))
        return entry


    # Cria rótulo que mostra o caminho previsto do link e atualiza quando os campos mudam
    def _create_info_label(self):
        self.info_label_bottom = tk.Label(self, text='<Destination>/<SourceName>', anchor='center', font=self.info_font, bg='#23272e', fg=self.accent)
        self.info_label_bottom.pack(pady=(30, 0), fill='x')
        self.source_path.trace_add('write', self._update_info_label)
        self.destination_path.trace_add('write', self._update_info_label)


    # Cria o botão principal que aciona a criação dos Pontos de Junção
    def _create_action_button(self):
        ctk.CTkButton(self, text='Create', command=self._create_junction_point, font=self.button_font, fg_color=self.button_bg, text_color=self.button_fg, hover_color='#6faaff', corner_radius=30, width=250, height=56).pack(pady=(35, 0))


    # Remove foco das entradas quando o usuário clica fora delas para melhorar UX
    def _clear_focus(self, event):
        widget = self.winfo_containing(event.x_root, event.y_root)
        if widget not in [self.source_entry, self.dest_entry]:
            self.source_entry.selection_clear()
            self.dest_entry.selection_clear()
            self.focus_set()


    # Atualiza o rótulo inferior com o caminho do link e normaliza separadores
    def _update_info_label(self, *args):
        source = self.source_path.get()
        destination = self.destination_path.get()
        if source and destination:
            source_name = os.path.basename(os.path.normpath(source))
            link_path = os.path.join(destination, source_name)
            link_path = link_path.replace('\\', '/').replace('"', '/')
            self.info_label_bottom.config(text=link_path, fg='#4f8cff')
        else:
            self.info_label_bottom.config(text='<Destination>/<SourceName>', fg='#4f8cff')


    # Abre diálogo para seleção da pasta de origem e atualiza a variável vinculada
    def _select_source(self):
        path = filedialog.askdirectory(title='Select Source Folder')
        if path:
            self.source_path.set(path)


    # Abre diálogo para seleção da pasta de destino e atualiza a variável vinculada
    def _select_destination(self):
        path = filedialog.askdirectory(title='Select Destination Folder')
        if path:
            self.destination_path.set(path)


    # Valida entradas, pede confirmação, chama mklink /J via subprocess e trata erros
    def _create_junction_point(self):
        source = self.source_path.get()
        destination = self.destination_path.get()
        if not source or not destination:
            messagebox.showerror('Error', 'Select both source and destination folders.')
            return
        source_name = os.path.basename(os.path.normpath(source))
        link_path = os.path.join(destination, source_name)
        confirm = messagebox.askyesno('Confirm', 'Are you sure you want to proceed?')
        if not confirm:
            return
        if os.path.exists(link_path):
            messagebox.showerror('Error', f'Destination folder already exists: {link_path}')
            return
        try:
            cmd = f'mklink /J "{link_path}" "{source}"'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                messagebox.showinfo('Success', f'Junction Point created:\n{link_path} -> {source}')
            else:
                messagebox.showerror('Error', f'Failed to create Junction Point:\n{result.stderr.strip()}')
        except Exception as e:
            messagebox.showerror('Error', f'Unexpected error:\n{str(e)}')


if __name__ == '__main__':
    app = GUI()
    app.mainloop()
