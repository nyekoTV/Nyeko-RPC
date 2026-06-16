import time
import os
import json
import shutil
from tkinter import messagebox, filedialog

import customtkinter as ctk
from PIL import Image
from pypresence import Presence


CONFIG_FILE = "config.json"

BG = "#080812"
CARD = "#121225"
PURPLE = "#c65cff"
PINK = "#ff6fff"
GREEN = "#45ff88"
RED = "#ff456b"
TEXT = "#f7eaff"
MUTED = "#bda9d6"

rpc = None


def save_config_data(data):
    with open(CONFIG_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def load_config():
    default_config = {
        "application_id": "",
        "activity_name": "Mon activité",
        "details": "blep",
        "state": "bloop",
        "large_image": "",
        "large_text": "",
        "local_avatar": "avatar.png"
    }

    if not os.path.exists(CONFIG_FILE):
        save_config_data(default_config)
        return default_config

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            default_config.update(data)
            return default_config
    except Exception:
        return default_config


config = load_config()


def save_config():
    config["application_id"] = id_entry.get().strip()
    config["activity_name"] = name_entry.get().strip()
    config["details"] = details_entry.get().strip()
    config["state"] = state_entry.get().strip()
    config["large_image"] = image_entry.get().strip()
    config["large_text"] = image_text_entry.get().strip()
    save_config_data(config)


def save_id_only():
    config["application_id"] = id_entry.get().strip()
    save_config_data(config)
    messagebox.showinfo("Sauvegardé", "Application ID sauvegardé dans config.json.")


def choose_avatar():
    file_path = filedialog.askopenfilename(
        title="Choisir une image pour le logiciel",
        filetypes=[("Images", "*.png *.jpg *.jpeg *.webp"), ("Tous les fichiers", "*.*")]
    )

    if not file_path:
        return

    try:
        extension = os.path.splitext(file_path)[1].lower()
        if extension not in [".png", ".jpg", ".jpeg", ".webp"]:
            messagebox.showerror("Erreur", "Choisis une image PNG, JPG, JPEG ou WEBP.")
            return

        target_path = "avatar.png"
        shutil.copy(file_path, target_path)

        config["local_avatar"] = target_path
        save_config()

        new_img = ctk.CTkImage(
            light_image=Image.open(target_path),
            dark_image=Image.open(target_path),
            size=(160, 160)
        )
        avatar_label.configure(image=new_img, text="")
        avatar_label.image = new_img

    except Exception as error:
        messagebox.showerror("Erreur", str(error))


def connect_rpc():
    global rpc

    try:
        client_id = id_entry.get().strip()
        activity_name = name_entry.get().strip()
        details = details_entry.get().strip()
        state = state_entry.get().strip()
        large_image = image_entry.get().strip()
        large_text = image_text_entry.get().strip()

        if not client_id:
            messagebox.showerror(
                "Erreur",
                "Mets ton Application ID Discord puis clique sur 'Sauvegarder l'ID'."
            )
            return

        if rpc is None:
            rpc = Presence(client_id)
            rpc.connect()

        update_data = {
            "details": details,
            "state": state,
            "start": time.time()
        }

        if large_image:
            update_data["large_image"] = large_image

        if large_text:
            update_data["large_text"] = large_text

        if activity_name:
            update_data["name"] = activity_name

        rpc.update(**update_data)

        save_config()

        activity_name_label.configure(text=activity_name or "Nom non défini")
        activity_title.configure(text=details or "Aucun texte")
        activity_state.configure(text=state or "Aucun sous-texte")
        activity_status.configure(text="● ACTIVITÉ EN COURS", text_color=GREEN)
        bottom_status.configure(text="● STATUT : ACTIVE", text_color=GREEN)

    except Exception as error:
        messagebox.showerror("Erreur", str(error))


def stop_rpc():
    global rpc

    try:
        if rpc:
            rpc.clear()
            rpc.close()
            rpc = None

        save_config()

        activity_status.configure(text="● ACTIVITÉ INACTIVE", text_color=RED)
        bottom_status.configure(text="● STATUT : INACTIVE", text_color=RED)

    except Exception as error:
        messagebox.showerror("Erreur", str(error))


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Nyeko RPC")
app.geometry("760x720")
app.minsize(620, 600)
app.resizable(True, True)
app.configure(fg_color=BG)

main = ctk.CTkScrollableFrame(
    app,
    fg_color=BG,
    corner_radius=0,
    scrollbar_button_color=PURPLE,
    scrollbar_button_hover_color=PINK
)
main.pack(fill="both", expand=True, padx=20, pady=20)

top_card = ctk.CTkFrame(
    main,
    fg_color=CARD,
    corner_radius=28,
    border_width=2,
    border_color="#62227e"
)
top_card.pack(fill="x", pady=(0, 24), ipady=20)

avatar_frame = ctk.CTkFrame(top_card, fg_color="transparent")
avatar_frame.pack(side="left", padx=25, pady=20)

avatar_file = config.get("local_avatar", "avatar.png")

if os.path.exists(avatar_file):
    avatar_img = ctk.CTkImage(
        light_image=Image.open(avatar_file),
        dark_image=Image.open(avatar_file),
        size=(160, 160)
    )
    avatar_label = ctk.CTkLabel(avatar_frame, image=avatar_img, text="")
else:
    avatar_label = ctk.CTkLabel(
        avatar_frame,
        text="Avatar",
        width=160,
        height=160,
        fg_color="#17172f",
        corner_radius=20,
        text_color=TEXT
    )

avatar_label.pack()

change_avatar_btn = ctk.CTkButton(
    avatar_frame,
    text="Changer l'image locale",
    command=choose_avatar,
    height=36,
    corner_radius=18,
    fg_color="#241433",
    hover_color="#3b2054",
    text_color=TEXT,
    font=("Segoe UI", 12, "bold")
)
change_avatar_btn.pack(pady=(12, 0))

activity_box = ctk.CTkFrame(
    top_card,
    fg_color="#0d0d1c",
    corner_radius=22,
    border_width=1,
    border_color="#244d34"
)
activity_box.pack(side="left", fill="both", expand=True, padx=(0, 25), pady=25)

activity_status = ctk.CTkLabel(
    activity_box,
    text="● ACTIVITÉ INACTIVE",
    text_color=RED,
    font=("Segoe UI", 16, "bold")
)
activity_status.pack(anchor="w", padx=25, pady=(20, 6))

activity_name_label = ctk.CTkLabel(
    activity_box,
    text=config.get("activity_name", "Mon activité"),
    text_color=TEXT,
    font=("Segoe UI", 15, "bold")
)
activity_name_label.pack(anchor="w", padx=25)

activity_title = ctk.CTkLabel(
    activity_box,
    text=config.get("details", "blep"),
    text_color=TEXT,
    font=("Segoe UI", 24, "bold")
)
activity_title.pack(anchor="w", padx=25, pady=(8, 0))

activity_state = ctk.CTkLabel(
    activity_box,
    text=config.get("state", "bloop"),
    text_color=MUTED,
    font=("Segoe UI", 18)
)
activity_state.pack(anchor="w", padx=25, pady=(8, 20))

ctk.CTkLabel(
    activity_box,
    text="Discord RPC",
    text_color=PURPLE,
    font=("Segoe UI", 18, "bold")
).pack(anchor="e", padx=25, pady=(0, 15))

ctk.CTkLabel(
    main,
    text="Nyeko RPC ♡",
    text_color=PURPLE,
    font=("Segoe UI", 46, "bold")
).pack(pady=(0, 0))

ctk.CTkLabel(
    main,
    text="• CUSTOM DISCORD ACTIVITY •",
    text_color=MUTED,
    font=("Segoe UI", 14, "bold")
).pack(pady=(0, 20))


def create_field(title, default, show=None):
    card = ctk.CTkFrame(
        main,
        fg_color=CARD,
        corner_radius=22,
        border_width=1,
        border_color="#33204a"
    )
    card.pack(fill="x", pady=10, ipady=14)

    ctk.CTkLabel(
        card,
        text=title,
        text_color=PURPLE,
        font=("Segoe UI", 15, "bold")
    ).pack(anchor="w", padx=25, pady=(8, 8))

    entry = ctk.CTkEntry(
        card,
        height=58,
        fg_color="#090914",
        border_color=PURPLE,
        border_width=2,
        corner_radius=14,
        text_color=TEXT,
        font=("Segoe UI", 17),
        show=show
    )
    entry.pack(fill="x", padx=25, pady=(0, 10))
    entry.insert(0, default)

    return entry


id_entry = create_field("🎮  APPLICATION ID DISCORD", config.get("application_id", ""))

save_id_btn = ctk.CTkButton(
    main,
    text="💾  SAUVEGARDER L'APPLICATION ID",
    command=save_id_only,
    height=48,
    corner_radius=24,
    fg_color="#241433",
    hover_color="#3b2054",
    text_color=TEXT,
    font=("Segoe UI", 14, "bold")
)
save_id_btn.pack(fill="x", pady=(0, 12))

name_entry = create_field("🏷️  NOM AFFICHÉ SUR DISCORD", config.get("activity_name", "Mon activité"))
details_entry = create_field("▤  TEXTE PRINCIPAL", config.get("details", "blep"))
state_entry = create_field("💬  SOUS-TEXTE", config.get("state", "bloop"))
image_entry = create_field("🖼️  IMAGE DISCORD : KEY OU URL PUBLIQUE", config.get("large_image", ""))
image_text_entry = create_field("🔎  TEXTE AU SURVOL DE L'IMAGE", config.get("large_text", ""))

start_btn = ctk.CTkButton(
    main,
    text="🚀  LANCER / MODIFIER L'ACTIVITÉ ✦",
    command=connect_rpc,
    height=70,
    corner_radius=35,
    fg_color=PURPLE,
    hover_color=PINK,
    text_color="white",
    font=("Segoe UI", 18, "bold")
)
start_btn.pack(fill="x", pady=(25, 16))

stop_btn = ctk.CTkButton(
    main,
    text="■  ARRÊTER L'ACTIVITÉ",
    command=stop_rpc,
    height=65,
    corner_radius=35,
    fg_color="transparent",
    hover_color="#1e1430",
    border_width=2,
    border_color=PURPLE,
    text_color=PURPLE,
    font=("Segoe UI", 17, "bold")
)
stop_btn.pack(fill="x")

status_card = ctk.CTkFrame(
    main,
    fg_color=CARD,
    corner_radius=18,
    border_width=1,
    border_color="#24243d"
)
status_card.pack(fill="x", pady=(25, 0), ipady=8)

bottom_status = ctk.CTkLabel(
    status_card,
    text="● STATUT : INACTIVE",
    text_color=RED,
    font=("Segoe UI", 15, "bold")
)
bottom_status.pack(anchor="w", padx=25, pady=16)

ctk.CTkLabel(
    main,
    text="♡ made with love by Nyeko ♡",
    text_color="#8d6baa",
    font=("Segoe UI", 13)
).pack(pady=(22, 0))

ctk.CTkLabel(
    main,
    text="Chaque utilisateur doit mettre son propre Application ID Discord.",
    text_color="#8d6baa",
    font=("Segoe UI", 11)
).pack(pady=(6, 0))

app.mainloop()
