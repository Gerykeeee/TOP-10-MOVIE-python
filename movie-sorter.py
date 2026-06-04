import customtkinter as ctk
import requests
from PIL import Image
from io import BytesIO

API_KEY = "IDE_JÖN_AZ_API_KULCSOD"
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w200"

GENRES = {
    "Akció": 28,
    "Vígjáték": 35,
    "Dráma": 18,
    "Sci-Fi": 878,
    "Horror": 27,
    "Animáció": 16
}

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MovieApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Top 10 Film Kereső")

        
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        
        self.geometry(f"{screen_width}x{screen_height}")
        
       
        try:
            self.state('zoomed')
        except:
            pass 

        
        self.home_frame = ctk.CTkFrame(self)
        self.home_frame.pack(fill="both", expand=True, padx=20, pady=20)

        self.cimke = ctk.CTkLabel(self.home_frame, text="Válassz egy műfajt!", font=("Arial", 28, "bold"))
        self.cimke.pack(pady=50) 

        for genre_name, genre_id in GENRES.items():
            gomb = ctk.CTkButton(
                self.home_frame, text=genre_name, font=("Arial", 18), height=40, width=200,
                command=lambda g_id=genre_id, g_name=genre_name: self.load_movies(g_id, g_name)
            )
            gomb.pack(pady=15)

       
        self.results_frame = ctk.CTkScrollableFrame(self)
        self.back_button = ctk.CTkButton(self, text="⬅ Vissza a műfajokhoz", font=("Arial", 16), command=self.show_home)

    def load_movies(self, genre_id, genre_name):
        self.home_frame.pack_forget()
        self.back_button.pack(pady=(15, 0))
        self.results_frame.pack(fill="both", expand=True, padx=20, pady=20)

        for widget in self.results_frame.winfo_children():
            widget.destroy()

        ctk.CTkLabel(self.results_frame, text=f"Top 10 {genre_name} film", font=("Arial", 26, "bold")).pack(pady=20)

        url = f"{BASE_URL}/discover/movie?api_key={API_KEY}&with_genres={genre_id}&sort_by=vote_average.desc&vote_count.gte=3000&language=hu-HU"
        
        try:
            valasz = requests.get(url)
            adat = valasz.json()
            filmek = adat.get("results", [])[:10]

            for film in filmek:
                self.create_movie_card(film)
                
        except Exception as e:
            ctk.CTkLabel(self.results_frame, text="Hiba történt az adatok letöltésekor!").pack()

    def create_movie_card(self, movie):
        card = ctk.CTkFrame(self.results_frame, fg_color="#2b2b2b")
        
        card.pack(fill="x", pady=10, padx=10)

        poster_path = movie.get("poster_path")
        if poster_path:
            img_url = f"{IMAGE_BASE_URL}{poster_path}"
            img_response = requests.get(img_url)
            img_data = Image.open(BytesIO(img_response.content))
            poster_img = ctk.CTkImage(light_image=img_data, dark_image=img_data, size=(120, 180)) 
            
            img_label = ctk.CTkLabel(card, image=poster_img, text="")
            img_label.pack(side="left", padx=15, pady=15)

        info_frame = ctk.CTkFrame(card, fg_color="transparent")
        
        info_frame.pack(side="left", fill="both", expand=True, padx=15, pady=15)

        cim = movie.get("title", "Ismeretlen cím")
        ev = movie.get("release_date", "N/A")[:4]
        ertekeles = movie.get("vote_average", "N/A")
        leiras = movie.get("overview", "Nincs elérhető magyar nyelvű leírás.")

        ctk.CTkLabel(info_frame, text=f"{cim} ({ev})", font=("Arial", 20, "bold"), text_color="#3498db").pack(anchor="w")
        ctk.CTkLabel(info_frame, text=f"⭐️ Értékelés: {ertekeles} / 10", font=("Arial", 16)).pack(anchor="w", pady=(5, 10))
        
        
        desc_box = ctk.CTkTextbox(info_frame, font=("Arial", 14), fg_color="transparent", wrap="word", height=100)
        desc_box.insert("0.0", leiras)          
        desc_box.configure(state="disabled")    
        desc_box.pack(fill="both", expand=True) 

    def show_home(self):
        self.results_frame.pack_forget()
        self.back_button.pack_forget()
        self.home_frame.pack(fill="both", expand=True, padx=20, pady=20)

if __name__ == "__main__":
    app = MovieApp()
    app.mainloop()