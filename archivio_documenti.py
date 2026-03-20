"""
╔══════════════════════════════════════════════════════════════╗
║           ARCHIVIO DOCUMENTI — Interfaccia Grafica           ║
║           Tkinter — zero installazioni necessarie            ║
╚══════════════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
import shutil
from datetime import datetime

# ── Cartella archivio e file dati ────────────────────────────
ARCHIVIO_DIR = os.path.join(os.path.expanduser("~"), "Desktop", "Archivio")
DATA_FILE    = os.path.join(ARCHIVIO_DIR, "archivio.json")
os.makedirs(ARCHIVIO_DIR, exist_ok=True)


# ═══════════════════════════════════════════════════════════════
#  GESTIONE DATI
# ═══════════════════════════════════════════════════════════════

def carica_archivio() -> list:
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            return []
    return []

def salva_archivio(archivio: list):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(archivio, f, indent=2, ensure_ascii=False)


# ═══════════════════════════════════════════════════════════════
#  APPLICAZIONE PRINCIPALE
# ═══════════════════════════════════════════════════════════════

class ArchivioDocumenti:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 Archivio Documenti")
        self.root.geometry("850x620")
        self.root.resizable(False, False)
        self.root.configure(bg="#1e1e2e")

        self.archivio = carica_archivio()

        self._build_header()
        self._build_tabs()

    # ── Header ───────────────────────────────────────────────
    def _build_header(self):
        header = tk.Frame(self.root, bg="#313244", pady=15)
        header.pack(fill="x")

        tk.Label(
            header,
            text="📚  ARCHIVIO DOCUMENTI",
            font=("Arial", 20, "bold"),
            bg="#313244", fg="#cdd6f4"
        ).pack()

        self.lbl_totale = tk.Label(
            header,
            text=self._testo_totale(),
            font=("Arial", 10),
            bg="#313244", fg="#a6adc8"
        )
        self.lbl_totale.pack()

    def _testo_totale(self) -> str:
        return f"{len(self.archivio)} documenti in archivio"

    def _aggiorna_totale(self):
        self.lbl_totale.config(text=self._testo_totale())

    # ── Tabs ─────────────────────────────────────────────────
    def _build_tabs(self):
        style = ttk.Style()
        style.theme_use("default")
        style.configure("TNotebook", background="#1e1e2e", borderwidth=0)
        style.configure("TNotebook.Tab",
                        background="#313244", foreground="#cdd6f4",
                        padding=[20, 8], font=("Arial", 11, "bold"))
        style.map("TNotebook.Tab",
                  background=[("selected", "#89b4fa")],
                  foreground=[("selected", "#1e1e2e")])

        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill="both", expand=True, padx=15, pady=15)

        self.frame_aggiungi  = tk.Frame(self.tabs, bg="#1e1e2e")
        self.frame_archivio  = tk.Frame(self.tabs, bg="#1e1e2e")

        self.tabs.add(self.frame_aggiungi, text="➕  Aggiungi")
        self.tabs.add(self.frame_archivio, text="🔍  Archivio")

        self._build_tab_aggiungi()
        self._build_tab_archivio()

    # ══════════════════════════════════════════════════════════
    #  TAB 1 — AGGIUNGI
    # ══════════════════════════════════════════════════════════
    def _build_tab_aggiungi(self):
        f = self.frame_aggiungi

        tk.Label(f, text="Aggiungi un documento all'archivio",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=(20, 15))

        form = tk.Frame(f, bg="#313244", padx=30, pady=25)
        form.pack(padx=40, pady=5, fill="x")

        # Selezione file
        tk.Label(form, text="File:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=0, column=0, sticky="w", pady=8)

        file_frame = tk.Frame(form, bg="#313244")
        file_frame.grid(row=0, column=1, columnspan=2, sticky="w", pady=8)

        self.lbl_file = tk.Label(file_frame, text="Nessun file selezionato",
                                  font=("Arial", 10), bg="#313244", fg="#6c7086", width=35)
        self.lbl_file.pack(side="left")

        tk.Button(file_frame, text="📂 Sfoglia",
                  font=("Arial", 10), bg="#89b4fa", fg="#1e1e2e",
                  relief="flat", padx=10, cursor="hand2",
                  command=self._sfoglia_file).pack(side="left", padx=10)

        # Nome documento
        tk.Label(form, text="Nome:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=1, column=0, sticky="w", pady=8)
        self.entry_nome = tk.Entry(form, font=("Arial", 12), width=35,
                                    bg="#45475a", fg="#cdd6f4",
                                    insertbackground="white", relief="flat")
        self.entry_nome.grid(row=1, column=1, padx=15, pady=8)

        # Descrizione
        tk.Label(form, text="Descrizione:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=2, column=0, sticky="nw", pady=8)
        self.entry_desc = tk.Text(form, font=("Arial", 11), width=35, height=3,
                                   bg="#45475a", fg="#cdd6f4",
                                   insertbackground="white", relief="flat")
        self.entry_desc.grid(row=2, column=1, padx=15, pady=8)

        # Bottone
        tk.Button(f, text="➕  AGGIUNGI ALL'ARCHIVIO",
                  font=("Arial", 12, "bold"),
                  bg="#a6e3a1", fg="#1e1e2e",
                  relief="flat", padx=20, pady=10,
                  cursor="hand2",
                  command=self._aggiungi_documento).pack(pady=20)

        self.lbl_feedback_add = tk.Label(f, text="", font=("Arial", 10),
                                          bg="#1e1e2e", fg="#a6e3a1")
        self.lbl_feedback_add.pack()

        self._file_selezionato = None

    def _sfoglia_file(self):
        path = filedialog.askopenfilename(
            title="Seleziona un file",
            filetypes=[
                ("Tutti i file supportati", "*.pdf *.png *.jpg *.jpeg *.gif *.bmp *.docx *.txt"),
                ("PDF", "*.pdf"),
                ("Immagini", "*.png *.jpg *.jpeg *.gif *.bmp"),
                ("Word", "*.docx"),
                ("Testo", "*.txt"),
                ("Tutti i file", "*.*"),
            ]
        )
        if path:
            self._file_selezionato = path
            nome_file = os.path.basename(path)
            self.lbl_file.config(text=nome_file, fg="#cdd6f4")
            # Auto-compila il nome se vuoto
            if not self.entry_nome.get():
                nome_senza_ext = os.path.splitext(nome_file)[0]
                self.entry_nome.insert(0, nome_senza_ext)

    def _aggiungi_documento(self):
        if not self._file_selezionato:
            messagebox.showerror("Errore", "Seleziona un file!")
            return

        nome = self.entry_nome.get().strip()
        if not nome:
            messagebox.showerror("Errore", "Inserisci un nome per il documento!")
            return

        desc = self.entry_desc.get("1.0", tk.END).strip()

        # Copia il file nell'archivio
        ext      = os.path.splitext(self._file_selezionato)[1]
        nuovo_id = datetime.now().strftime("%Y%m%d_%H%M%S")
        nome_file_archivio = f"{nuovo_id}{ext}"
        dest = os.path.join(ARCHIVIO_DIR, nome_file_archivio)

        try:
            shutil.copy2(self._file_selezionato, dest)
        except Exception as e:
            messagebox.showerror("Errore", f"Impossibile copiare il file:\n{e}")
            return

        # Salva metadati
        doc = {
            "id":          nuovo_id,
            "nome":        nome,
            "descrizione": desc,
            "file":        nome_file_archivio,
            "tipo":        ext.lower(),
            "aggiunto":    datetime.now().strftime("%d/%m/%Y %H:%M"),
        }
        self.archivio.append(doc)
        salva_archivio(self.archivio)
        self._aggiorna_totale()
        self._aggiorna_lista()

        self.lbl_feedback_add.config(text=f"✔  '{nome}' aggiunto all'archivio!")

        # Pulisci
        self._file_selezionato = None
        self.lbl_file.config(text="Nessun file selezionato", fg="#6c7086")
        self.entry_nome.delete(0, tk.END)
        self.entry_desc.delete("1.0", tk.END)

    # ══════════════════════════════════════════════════════════
    #  TAB 2 — ARCHIVIO / CERCA
    # ══════════════════════════════════════════════════════════
    def _build_tab_archivio(self):
        f = self.frame_archivio

        tk.Label(f, text="Archivio documenti",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=(20, 10))

        # Barra ricerca
        cerca_frame = tk.Frame(f, bg="#1e1e2e")
        cerca_frame.pack(fill="x", padx=40, pady=5)

        tk.Label(cerca_frame, text="🔍 Cerca:",
                 font=("Arial", 11), bg="#1e1e2e", fg="#cdd6f4").pack(side="left")

        self.entry_cerca = tk.Entry(cerca_frame, font=("Arial", 11), width=30,
                                     bg="#45475a", fg="#cdd6f4",
                                     insertbackground="white", relief="flat")
        self.entry_cerca.pack(side="left", padx=10)
        self.entry_cerca.bind("<KeyRelease>", lambda e: self._aggiorna_lista())

        tk.Button(cerca_frame, text="Tutti",
                  font=("Arial", 10), bg="#313244", fg="#cdd6f4",
                  relief="flat", padx=10, cursor="hand2",
                  command=self._reset_cerca).pack(side="left")

        # Lista documenti
        cols = ("Nome", "Descrizione", "Tipo", "Aggiunto il")
        self.tree = ttk.Treeview(f, columns=cols, show="headings", height=10)

        style = ttk.Style()
        style.configure("Treeview",
                        background="#313244", foreground="#cdd6f4",
                        fieldbackground="#313244",
                        font=("Arial", 11), rowheight=30)
        style.configure("Treeview.Heading",
                        background="#45475a", foreground="#89b4fa",
                        font=("Arial", 11, "bold"))
        style.map("Treeview",
                  background=[("selected", "#89b4fa")],
                  foreground=[("selected", "#1e1e2e")])

        self.tree.heading("Nome",        text="Nome")
        self.tree.heading("Descrizione", text="Descrizione")
        self.tree.heading("Tipo",        text="Tipo")
        self.tree.heading("Aggiunto il", text="Aggiunto il")

        self.tree.column("Nome",        width=220, anchor="w")
        self.tree.column("Descrizione", width=280, anchor="w")
        self.tree.column("Tipo",        width=60,  anchor="center")
        self.tree.column("Aggiunto il", width=140, anchor="center")

        self.tree.pack(padx=40, pady=10, fill="x")
        self.tree.bind("<Double-Button-1>", self._apri_documento)

        # Bottoni azioni
        btn_frame = tk.Frame(f, bg="#1e1e2e")
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="📂  APRI",
                  font=("Arial", 11, "bold"),
                  bg="#89b4fa", fg="#1e1e2e",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=self._apri_selezionato).pack(side="left", padx=8)

        tk.Button(btn_frame, text="✏️  MODIFICA",
                  font=("Arial", 11, "bold"),
                  bg="#fab387", fg="#1e1e2e",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=self._modifica_selezionato).pack(side="left", padx=8)

        tk.Button(btn_frame, text="🗑️  ELIMINA",
                  font=("Arial", 11, "bold"),
                  bg="#f38ba8", fg="#1e1e2e",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=self._elimina_selezionato).pack(side="left", padx=8)

        tk.Label(f, text="Doppio click per aprire un documento",
                 font=("Arial", 9), bg="#1e1e2e", fg="#6c7086").pack()

        self._aggiorna_lista()

    def _aggiorna_lista(self):
        filtro = self.entry_cerca.get().strip().lower() if hasattr(self, "entry_cerca") else ""

        for row in self.tree.get_children():
            self.tree.delete(row)

        for doc in self.archivio:
            if filtro and filtro not in doc["nome"].lower() and filtro not in doc.get("descrizione", "").lower():
                continue
            self.tree.insert("", "end", iid=doc["id"], values=(
                doc["nome"],
                doc.get("descrizione", "")[:50] + ("..." if len(doc.get("descrizione", "")) > 50 else ""),
                doc["tipo"],
                doc["aggiunto"],
            ))

    def _reset_cerca(self):
        self.entry_cerca.delete(0, tk.END)
        self._aggiorna_lista()

    def _get_doc_selezionato(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Attenzione", "Seleziona un documento prima!")
            return None
        doc_id = sel[0]
        return next((d for d in self.archivio if d["id"] == doc_id), None)

    def _apri_documento(self, event=None):
        self._apri_selezionato()

    def _apri_selezionato(self):
        doc = self._get_doc_selezionato()
        if not doc:
            return
        path = os.path.join(ARCHIVIO_DIR, doc["file"])
        if os.path.exists(path):
            os.startfile(path)
        else:
            messagebox.showerror("Errore", f"File non trovato:\n{path}")

    def _modifica_selezionato(self):
        doc = self._get_doc_selezionato()
        if not doc:
            return

        # Finestra modifica
        win = tk.Toplevel(self.root)
        win.title("✏️ Modifica documento")
        win.geometry("450x300")
        win.configure(bg="#1e1e2e")
        win.resizable(False, False)

        tk.Label(win, text="Modifica documento",
                 font=("Arial", 13, "bold"), bg="#1e1e2e", fg="#89b4fa").pack(pady=15)

        form = tk.Frame(win, bg="#313244", padx=20, pady=20)
        form.pack(padx=20, fill="x")

        tk.Label(form, text="Nome:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=0, column=0, sticky="w", pady=8)
        entry_nome = tk.Entry(form, font=("Arial", 11), width=30,
                               bg="#45475a", fg="#cdd6f4",
                               insertbackground="white", relief="flat")
        entry_nome.insert(0, doc["nome"])
        entry_nome.grid(row=0, column=1, padx=10, pady=8)

        tk.Label(form, text="Descrizione:", font=("Arial", 11),
                 bg="#313244", fg="#cdd6f4").grid(row=1, column=0, sticky="nw", pady=8)
        entry_desc = tk.Text(form, font=("Arial", 11), width=30, height=3,
                              bg="#45475a", fg="#cdd6f4",
                              insertbackground="white", relief="flat")
        entry_desc.insert("1.0", doc.get("descrizione", ""))
        entry_desc.grid(row=1, column=1, padx=10, pady=8)

        def salva_modifica():
            nuovo_nome = entry_nome.get().strip()
            nuova_desc = entry_desc.get("1.0", tk.END).strip()
            if not nuovo_nome:
                messagebox.showerror("Errore", "Il nome non può essere vuoto!")
                return
            doc["nome"]        = nuovo_nome
            doc["descrizione"] = nuova_desc
            salva_archivio(self.archivio)
            self._aggiorna_lista()
            win.destroy()

        tk.Button(win, text="💾  SALVA",
                  font=("Arial", 11, "bold"),
                  bg="#a6e3a1", fg="#1e1e2e",
                  relief="flat", padx=15, pady=8,
                  cursor="hand2",
                  command=salva_modifica).pack(pady=15)

    def _elimina_selezionato(self):
        doc = self._get_doc_selezionato()
        if not doc:
            return

        if messagebox.askyesno("Conferma", f"Eliminare '{doc['nome']}' dall'archivio?\nIl file verrà rimosso definitivamente."):
            # Elimina il file fisico
            path = os.path.join(ARCHIVIO_DIR, doc["file"])
            if os.path.exists(path):
                os.remove(path)

            # Rimuovi dai metadati
            self.archivio = [d for d in self.archivio if d["id"] != doc["id"]]
            salva_archivio(self.archivio)
            self._aggiorna_totale()
            self._aggiorna_lista()


# ═══════════════════════════════════════════════════════════════
#  AVVIO
# ═══════════════════════════════════════════════════════════════

if __name__ == "__main__":
    root = tk.Tk()
    app = ArchivioDocumenti(root)
    root.mainloop()
