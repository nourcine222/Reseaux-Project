"""NetTools - one-tool edition: Base64 and Hex Encoding Tools."""

import random

import customtkinter as ctk

from modules.encoding_tools import decode_base64, decode_hex, encode_base64, encode_hex


BACKGROUND = "#0B1120"
SIDEBAR = "#111B2E"
CARD = "#17243A"
ACCENT = "#38BDF8"
TEXT = "#F1F5F9"
MUTED = "#94A3B8"


class NetToolsApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("NetTools | Encoding Tools")
        self.geometry("1180x760")
        self.minsize(940, 620)
        self.configure(fg_color=BACKGROUND)

        self._create_sidebar()
        self.main_area = ctk.CTkFrame(self, fg_color=BACKGROUND, corner_radius=0)
        self.main_area.pack(side="right", fill="both", expand=True)
        self.show_dashboard()

    def _create_sidebar(self):
        sidebar = ctk.CTkFrame(self, width=235, corner_radius=0, fg_color=SIDEBAR)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="NETTOOLS",
            font=("Arial", 25, "bold"),
            text_color=ACCENT,
        ).pack(pady=(28, 4))
        ctk.CTkLabel(
            sidebar,
            text="ENCODING TOOL",
            font=("Arial", 10),
            text_color=MUTED,
        ).pack(pady=(0, 25))

        self.dashboard_button = ctk.CTkButton(
            sidebar,
            text="Dashboard",
            height=40,
            corner_radius=8,
            anchor="w",
            fg_color="transparent",
            hover_color="#253550",
            text_color="#E2E8F0",
            font=("Arial", 13),
            command=self.show_dashboard,
        )
        self.dashboard_button.pack(fill="x", padx=13, pady=3)

        self.tool_button = ctk.CTkButton(
            sidebar,
            text="Encoding Tools",
            height=40,
            corner_radius=8,
            anchor="w",
            fg_color="transparent",
            hover_color="#253550",
            text_color="#E2E8F0",
            font=("Arial", 13),
            command=self.show_encoding_page,
        )
        self.tool_button.pack(fill="x", padx=13, pady=3)

        footer = ctk.CTkFrame(sidebar, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=17, pady=19)
        ctk.CTkLabel(
            footer,
            text="DEVELOPED BY",
            font=("Arial", 10, "bold"),
            text_color="#64748B",
        ).pack(anchor="w")
        ctk.CTkLabel(
            footer,
            text="Nourcine Gharbi\nWael Mbarki",
            font=("Arial", 12, "bold"),
            text_color=TEXT,
            justify="left",
        ).pack(anchor="w", pady=(5, 0))

    def _clear(self):
        for widget in self.main_area.winfo_children():
            widget.destroy()

    def _select_navigation(self, selected):
        self.dashboard_button.configure(
            fg_color="#1D3553" if selected == "dashboard" else "transparent"
        )
        self.tool_button.configure(
            fg_color="#1D3553" if selected == "tool" else "transparent"
        )

    def _scroll_area(self):
        body = ctk.CTkScrollableFrame(
            self.main_area,
            fg_color=BACKGROUND,
            corner_radius=0,
        )
        body.pack(fill="both", expand=True)
        return body

    def show_dashboard(self):
        self._clear()
        self._select_navigation("dashboard")
        body = self._scroll_area()

        ctk.CTkLabel(
            body,
            text="Welcome to NetTools",
            font=("Arial", 31, "bold"),
            text_color=TEXT,
        ).pack(anchor="w", padx=35, pady=(32, 4))
        ctk.CTkLabel(
            body,
            text="A focused, fully tested encoding utility.",
            font=("Arial", 14),
            text_color=MUTED,
        ).pack(anchor="w", padx=35, pady=(0, 18))

        intro = ctk.CTkFrame(body, fg_color=CARD, corner_radius=15)
        intro.pack(fill="x", padx=35, pady=8)
        ctk.CTkLabel(
            intro,
            text="ENCODING MADE SIMPLE",
            font=("Arial", 19, "bold"),
            text_color=ACCENT,
        ).pack(anchor="w", padx=22, pady=(18, 5))
        ctk.CTkLabel(
            intro,
            text="Encode or decode UTF-8 text using Base64 or hexadecimal.\n"
            "Developed by Nourcine Gharbi and Wael Mbarki.",
            font=("Arial", 13),
            text_color="#CBD5E1",
            justify="left",
        ).pack(anchor="w", padx=22, pady=(3, 18))

        card = ctk.CTkFrame(
            body,
            fg_color=CARD,
            corner_radius=12,
            border_width=1,
            border_color="#263B56",
        )
        card.pack(fill="x", padx=35, pady=18)
        ctk.CTkLabel(
            card,
            text="Base64 & Hex Converter",
            font=("Arial", 17, "bold"),
            text_color=TEXT,
        ).pack(anchor="w", padx=20, pady=(18, 4))
        ctk.CTkLabel(
            card,
            text="Test encoding and decoding without external services or hardware.",
            font=("Arial", 13),
            text_color=MUTED,
        ).pack(anchor="w", padx=20, pady=(0, 12))
        ctk.CTkButton(
            card,
            text="Open Encoding Tools",
            height=36,
            fg_color="#0369A1",
            hover_color="#0284C7",
            command=self.show_encoding_page,
        ).pack(anchor="w", padx=20, pady=(0, 18))

    @staticmethod
    def _label(parent, text):
        ctk.CTkLabel(
            parent,
            text=text,
            font=("Arial", 12, "bold"),
            text_color="#CBD5E1",
        ).pack(anchor="w", padx=20, pady=(12, 4))

    @staticmethod
    def _write(output, text):
        output.configure(state="normal")
        output.delete("1.0", "end")
        output.insert("1.0", text)
        output.configure(state="disabled")

    def show_encoding_page(self):
        self._clear()
        self._select_navigation("tool")
        body = self._scroll_area()

        ctk.CTkLabel(
            body,
            text="Base64 & Hex Converter",
            font=("Arial", 28, "bold"),
            text_color=ACCENT,
        ).pack(anchor="w", padx=35, pady=(34, 5))
        ctk.CTkLabel(
            body,
            text="Encode or decode UTF-8 text using Base64 or hexadecimal.",
            font=("Arial", 13),
            text_color=MUTED,
        ).pack(anchor="w", padx=35, pady=(0, 17))

        panel = ctk.CTkFrame(body, fg_color=CARD, corner_radius=14)
        panel.pack(fill="x", padx=35, pady=6)
        self._label(panel, "Text or encoded input")
        source = ctk.CTkTextbox(
            panel,
            height=125,
            fg_color="#0F1A2B",
            border_width=1,
            border_color="#334155",
        )
        source.pack(fill="x", padx=20, pady=(0, 3))

        self._label(panel, "Result")
        output = ctk.CTkTextbox(
            panel,
            height=145,
            fg_color="#0F1A2B",
            border_width=1,
            border_color="#334155",
        )
        output.pack(fill="x", padx=20, pady=(0, 18))
        output.configure(state="disabled")

        def transform(operation):
            try:
                self._write(output, operation(source.get("1.0", "end-1c")))
            except ValueError as exc:
                self._write(output, f"Error: {exc}")

        button_row = ctk.CTkFrame(panel, fg_color="transparent")
        button_row.pack(anchor="w", padx=20, pady=(12, 0))
        choices = (
            ("Base64 encode", encode_base64),
            ("Base64 decode", decode_base64),
            ("Hex encode", encode_hex),
            ("Hex decode", decode_hex),
        )
        for label, operation in choices:
            ctk.CTkButton(
                button_row,
                text=label,
                width=130,
                command=lambda selected=operation: transform(selected),
            ).pack(side="left", padx=(0, 7), pady=2)

        def random_text():
            sample = f"NetTools test {random.randint(1000, 9999)}"
            source.delete("1.0", "end")
            source.insert("1.0", sample)
            transform(encode_base64)

        def random_base64():
            sample = f"NetTools test {random.randint(1000, 9999)}"
            source.delete("1.0", "end")
            source.insert("1.0", encode_base64(sample))
            transform(decode_base64)

        def random_hex():
            sample = f"NetTools test {random.randint(1000, 9999)}"
            source.delete("1.0", "end")
            source.insert("1.0", encode_hex(sample))
            transform(decode_hex)

        sample_row = ctk.CTkFrame(panel, fg_color="transparent")
        sample_row.pack(anchor="w", padx=20, pady=(9, 15))
        for label, callback in (
            ("Random text", random_text),
            ("Random Base64", random_base64),
            ("Random Hex", random_hex),
        ):
            ctk.CTkButton(
                sample_row,
                text=label,
                height=34,
                fg_color="#334155",
                hover_color="#475569",
                command=callback,
            ).pack(side="left", padx=(0, 8))


if __name__ == "__main__":
    app = NetToolsApp()
    app.mainloop()
