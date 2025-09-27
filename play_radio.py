import tkinter as tk
from tkinter import PhotoImage
import os
import vlc
import yaml
from configparser import ConfigParser
from PIL import Image, ImageTk

class RadioPlayer:
    def __init__(self, master):
        self.master = master
        master.title("Player de Rádios")
        master.geometry("400x500")
        master.configure(bg="#2c3e50")

        self.radio_ids = sorted([f.split('.')[0] for f in os.listdir('radios/radios_pls')])
        self.current_radio_index = 0
        self.is_playing = False

        self.instance = vlc.Instance('--no-xlib')
        self.player = self.instance.media_player_new()

        self.create_widgets()
        self.load_radio()

    def create_widgets(self):
        # Frame Central
        self.info_frame = tk.Frame(self.master, bg="#34495e")
        self.info_frame.pack(pady=20, padx=20, fill="x")

        # Logo da Rádio
        self.logo_label = tk.Label(self.info_frame, bg="#34495e")
        self.logo_label.pack(pady=10)

        # Informações da Rádio
        self.info_label = tk.Label(self.info_frame, text="", bg="#34495e", fg="white", font=("Helvetica", 12))
        self.info_label.pack(pady=10)

        # Frame de Controles
        self.controls_frame = tk.Frame(self.master, bg="#2c3e50")
        self.controls_frame.pack(pady=20)

        # Botão Anterior
        self.prev_button = tk.Button(self.controls_frame, text="<<", command=self.prev_radio, bg="#3498db", fg="white", font=("Helvetica", 14, "bold"), width=5)
        self.prev_button.grid(row=0, column=0, padx=10)

        # Botão Play/Pause
        self.play_pause_button = tk.Button(self.controls_frame, text="|>", command=self.toggle_play_pause, bg="#2ecc71", fg="white", font=("Helvetica", 14, "bold"), width=5)
        self.play_pause_button.grid(row=0, column=1, padx=10)

        # Botão Próximo
        self.next_button = tk.Button(self.controls_frame, text=">>", command=self.next_radio, bg="#3498db", fg="white", font=("Helvetica", 14, "bold"), width=5)
        self.next_button.grid(row=0, column=2, padx=10)

    def load_radio(self):
        radio_id = self.radio_ids[self.current_radio_index]

        # Carregar informações do YAML
        try:
            with open(f'radios/radios_infos/{radio_id}.yaml', 'r', encoding='utf-8') as file:
                info = yaml.safe_load(file)
                info_text = f"Rádio: {info['radio']}\n"
                info_text += f"Cidade: {info['cidade']}\n"
                info_text += f"Estado: {info['estado']}\n"
                info_text += f"País: {info['pais']}"
                self.info_label.config(text=info_text)
        except FileNotFoundError:
            self.info_label.config(text=f"Informações não encontradas para a rádio ID: {radio_id}")
        except Exception as e:
            self.info_label.config(text=f"Erro ao ler informações: {e}")


        # Carregar logo
        try:
            image = Image.open(f'radios/radios_logos/{radio_id}.jpg')
            image = image.resize((150, 150), Image.LANCZOS)
            logo = ImageTk.PhotoImage(image)
            self.logo_label.config(image=logo)
            self.logo_label.image = logo
        except FileNotFoundError:
            # Se não encontrar a imagem, pode-se usar uma imagem padrão
            default_image = Image.new('RGB', (150, 150), color = 'grey')
            logo = ImageTk.PhotoImage(default_image)
            self.logo_label.config(image=logo)
            self.logo_label.image = logo
        except Exception as e:
            print(f"Erro ao carregar logo: {e}")

        # Carregar URL do .pls
        try:
            config = ConfigParser()
            config.read(f'radios/radios_pls/{radio_id}.pls')
            section_name = config.sections()[0] # Pega o nome da primeira seção, seja ela "Playlist" ou "playlist"
            self.stream_url = config[section_name]['File1']
            media = self.instance.media_new(self.stream_url)
            self.player.set_media(media)

            if self.is_playing:
                self.player.play()

        except Exception as e:
            print(f"Erro ao carregar a rádio: {e}")

    def toggle_play_pause(self):
        if self.is_playing:
            self.player.pause()
            self.play_pause_button.config(text="|>", bg="#2ecc71")
        else:
            self.player.play()
            self.play_pause_button.config(text="||", bg="#e74c3c")
        self.is_playing = not self.is_playing

    def next_radio(self):
        self.current_radio_index = (self.current_radio_index + 1) % len(self.radio_ids)
        self.load_radio()

    def prev_radio(self):
        self.current_radio_index = (self.current_radio_index - 1) % len(self.radio_ids)
        self.load_radio()

if __name__ == "__main__":
    root = tk.Tk()
    app = RadioPlayer(root)
    root.mainloop()