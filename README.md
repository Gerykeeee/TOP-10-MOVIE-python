# 🎬 Top 10 Film Kereső / Top 10 Movie Finder (Python GUI)

*[🇬🇧 Scroll down for the English version](#-english-version)*

---

## 🇭🇺 Magyar Verzió

Ez egy modern, reszponzív grafikus alkalmazás (GUI), amely a TMDB (The Movie Database) API-t használja. A program segítségével különböző műfajokra (Akció, Vígjáték, Dráma, stb.) kereshetsz rá, és a rendszer kilistázza az adott kategória 10 legjobb, legnépszerűbb filmjét. Minden filmhez megjelenik a hivatalos moziplakát, a kiadás éve, az értékelés és egy rövid leírás.

### 🚀 Funkciók
* Reszponzív dizájn: Az ablak mérete és a szövegek tördelése automatikusan igazodik a képernyődhöz.
* Dinamikus képletöltés: A filmek borítóit a program menet közben tölti le és jeleníti meg a memóriából.
* Minőségi szűrő: Csak a legalább 3000 szavazattal rendelkező, magasra értékelt filmeket listázza ki, így elkerülve az ismeretlen "zs-kategóriás" találatokat.
* Sötét téma: Szemkímélő, modern felület a customtkinter könyvtár segítségével.

### 🛠️ Telepítés és Használat

A program futtatásához a gépedre telepítve kell lennie a Pythonnak.

1. Könyvtárak telepítése
Nyiss egy parancssort, és futtasd le az alábbi parancsot a szükséges kiegészítők letöltéséhez:
pip install customtkinter requests Pillow

2. API Kulcs beállítása
* Regisztrálj egy ingyenes fiókot a themoviedb.org oldalon, és kérj egy fejlesztői (Developer) API kulcsot.
* Nyisd meg a letöltött Python fájlt, és cseréld ki az API_KEY = "IDE_MASOLD_A_TMDB_API_KULCSODAT" sort a saját kulcsodra.

3. Indítás
Futtasd le a programot a kódszerkesztődben vagy a terminálból, válassz egy műfajt, és böngéssz a legjobb filmek között!

### ⚠️ Fontos Megjegyzés
Biztonsági okokból a publikus tárolóba nem töltöttem fel a saját API kulcsomat. A kód csak akkor működik, ha az utasításoknak megfelelően megadod a sajátodat.

---

## 🇬🇧 English Version

A modern, responsive graphical user interface (GUI) application powered by the TMDB (The Movie Database) API. This program allows you to select various genres (Action, Comedy, Drama, etc.) and discover the top 10 highest-rated, most popular movies in that category. Each entry features the official movie poster, release year, user rating, and a brief plot summary.

### 🚀 Features
* Responsive Design: The window size and text wrapping automatically adjust to your screen resolution.
* Dynamic Image Loading: Movie posters are fetched and displayed in-memory on the fly.
* Quality Filter: Only highly-rated movies with at least 3000 votes are displayed to ensure quality recommendations.
* Dark Mode: A sleek, modern UI built with the customtkinter library.

### 🛠️ Installation & Usage

You need to have Python installed on your machine to run this program.

1. Install Dependencies
Open your terminal or command prompt and run the following command:
pip install customtkinter requests Pillow

2. Setup API Key
* Register for a free account at themoviedb.org and request a Developer API key.
* Open the Python script and insert your key into the API_KEY = "IDE_MASOLD_A_TMDB_API_KULCSODAT" variable.

3. Run the App
Execute the script, pick a genre, and start exploring the best movies!

### ⚠️ Important Note
For security reasons, I have not included my personal API key in this public repository. The code will only work if you provide your own key as described in the setup instructions.
