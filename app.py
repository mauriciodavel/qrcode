from pathlib import Path
from tkinter import Tk, StringVar, filedialog, messagebox, ttk

import qrcode
from PIL import Image, ImageTk


class QRCodeApp:
    def __init__(self, root: Tk) -> None:
        self.root = root
        self.root.title("Gerador de QR Code")
        self.root.geometry("520x560")
        self.root.resizable(False, False)

        self.link_var = StringVar()
        self.status_var = StringVar(value="Digite um link para gerar o QR Code.")
        self.qr_image = None
        self.qr_preview = None

        self._build_interface()

    def _build_interface(self) -> None:
        main = ttk.Frame(self.root, padding=24)
        main.pack(fill="both", expand=True)

        title = ttk.Label(
            main,
            text="Gerador de QR Code",
            font=("Segoe UI", 18, "bold"),
        )
        title.pack(anchor="w")

        subtitle = ttk.Label(
            main,
            text="Cole um link, gere o QR Code e baixe em PNG.",
            font=("Segoe UI", 10),
        )
        subtitle.pack(anchor="w", pady=(4, 22))

        link_label = ttk.Label(main, text="Link")
        link_label.pack(anchor="w")

        link_entry = ttk.Entry(main, textvariable=self.link_var, width=64)
        link_entry.pack(fill="x", pady=(6, 14))
        link_entry.focus()

        buttons = ttk.Frame(main)
        buttons.pack(fill="x", pady=(0, 18))

        generate_button = ttk.Button(
            buttons,
            text="Gerar QR Code",
            command=self.generate_qrcode,
        )
        generate_button.pack(side="left")

        save_button = ttk.Button(
            buttons,
            text="Baixar PNG",
            command=self.save_qrcode,
        )
        save_button.pack(side="left", padx=(10, 0))

        preview_frame = ttk.Frame(main, width=360, height=360, relief="solid")
        preview_frame.pack(pady=(4, 18))
        preview_frame.pack_propagate(False)

        self.preview_label = ttk.Label(
            preview_frame,
            text="O QR Code aparecerá aqui",
            anchor="center",
        )
        self.preview_label.pack(fill="both", expand=True)

        status = ttk.Label(
            main,
            textvariable=self.status_var,
            foreground="#555555",
            wraplength=460,
        )
        status.pack(anchor="w")

        self.root.bind("<Return>", lambda _event: self.generate_qrcode())

    def generate_qrcode(self) -> None:
        link = self.link_var.get().strip()

        if not link:
            messagebox.showwarning("Link obrigatório", "Digite um link para gerar o QR Code.")
            return

        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=10,
            border=4,
        )
        qr.add_data(link)
        qr.make(fit=True)

        self.qr_image = qr.make_image(fill_color="black", back_color="white").convert("RGB")

        preview = self.qr_image.resize((320, 320), Image.Resampling.LANCZOS)
        self.qr_preview = ImageTk.PhotoImage(preview)
        self.preview_label.configure(image=self.qr_preview, text="")

        self.status_var.set("QR Code gerado. Clique em Baixar PNG para salvar.")

    def save_qrcode(self) -> None:
        if self.qr_image is None:
            messagebox.showinfo("Nada para baixar", "Gere um QR Code antes de baixar.")
            return

        file_path = filedialog.asksaveasfilename(
            title="Salvar QR Code",
            defaultextension=".png",
            initialfile="qrcode.png",
            filetypes=[("Imagem PNG", "*.png")],
        )

        if not file_path:
            return

        output_path = Path(file_path)
        self.qr_image.save(output_path, format="PNG")
        self.status_var.set(f"QR Code salvo em: {output_path}")
        messagebox.showinfo("Download concluído", "QR Code salvo com sucesso.")


def main() -> None:
    root = Tk()
    QRCodeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
