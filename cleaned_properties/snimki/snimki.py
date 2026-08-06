import os
import re
import time
import requests
import cv2
import numpy as np
from PIL import Image
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import tkinter as tk
from tkinter import messagebox, ttk
import threading
import sys

# Проверка дали програмата е компилирана в самостоятелно .exe
if getattr(sys, 'frozen', False):
    # Взема реалния път до папката, КЪДЕТО СЕ НАМИРА .exe ФАЙЛЪТ
    CURRENT_DIR = os.path.dirname(sys.executable)
else:
    # Обикновен режим за разработка (когато пускате кода от PyCharm)
    CURRENT_DIR = os.path.dirname(os.path.abspath(__file__)) if '__file__' in locals() else os.getcwd()

LOGO_PATH = os.path.join(CURRENT_DIR, "logo.png")


def smart_remove_red_text_and_brand(image_path, logo_path, output_path):
    img_cv = cv2.imread(image_path)
    if img_cv is None: return
    hsv = cv2.cvtColor(img_cv, cv2.COLOR_BGR2HSV)

    # Пълни диапазони за улавяне на червения воден знак на Imot.bg
    lower_red1 = np.array([0, 40, 40])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([170, 40, 40])
    upper_red2 = np.array([180, 255, 255])

    mask = cv2.inRange(hsv, lower_red1, upper_red1) + cv2.inRange(hsv, lower_red2, upper_red2)
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
    cleaned_rgb = cv2.cvtColor(cv2.inpaint(img_cv, mask, 7, cv2.INPAINT_NS), cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(cleaned_rgb).convert("RGBA")
    width, height = img_pil.size

    # Зареждане и преоразмеряване на новото лого спрямо ширината на снимката
    logo = Image.open(logo_path).convert("RGBA")
    logo = logo.resize((width, int(width * (logo.size[1] / logo.size[0]))), Image.Resampling.LANCZOS)
    logo_np = np.array(logo)

    # Премахване на белия фон от логото и задаване на 50% прозрачност
    white_bg_mask = (logo_np[:, :, 0] > 230) & (logo_np[:, :, 1] > 230) & (logo_np[:, :, 2] > 230)
    logo_np[white_bg_mask, 3] = 0
    logo_np[~white_bg_mask, 3] = (logo_np[~white_bg_mask, 3] * 0.50).astype(np.uint8)
    logo = Image.fromarray(logo_np, "RGBA")

    # Поставяне на логото в центъра на снимката
    watermark_layer = Image.new("RGBA", img_pil.size, (0, 0, 0, 0))
    watermark_layer.paste(logo, (0, (height - logo.size[1]) // 2), logo)
    Image.alpha_composite(img_pil, watermark_layer).convert("RGB").save(output_path, "JPEG", quality=95)


def run_downloader(url, status_label, progress_bar, start_button):
    if not os.path.exists(LOGO_PATH):
        messagebox.showerror("Липсва лого",
                             f"Моля, поставете Вашето лого с име 'logo.png' в същата папка!\n\nТърсен път:\n{LOGO_PATH}")
        start_button.config(state=tk.NORMAL)
        return
    try:
        status_label.config(text="🌐 Стартиране на браузъра...")
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")  # Скрива браузъра за по-гладка работа
        options.add_argument("window-size=1920,1080")
        options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        options.add_argument("--disable-blink-features=AutomationControlled")

        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument",
                               {"source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"})
        driver.get(url)
        time.sleep(4)

        session = requests.Session()
        for c in driver.get_cookies():
            session.cookies.set(c['name'], c['value'])

        soup = BeautifulSoup(driver.page_source, 'html.parser')
        driver.quit()

        # Извличане на цена
        price = "Неизвестна_Цена"
        for tag in soup.find_all(['div', 'span', 'strong', 'h1']):
            text = tag.get_text(strip=True)
            if ('EUR' in text or 'лв' in text) and any(char.isdigit() for char in text) and len(text) < 25:
                price = text.replace(" ", "_").replace("€", "EUR").replace("EUR", "_EUR")
                break

        # Извличане на квартал
        neighborhood = "Неизвестен_Квартал"
        location_tag = soup.find('span', class_=re.compile(r'location')) or soup.find('div', class_='location')
        if location_tag:
            neighborhood = location_tag.get_text(strip=True).split(',')[-1].strip().replace("кв.", "").replace("гр.",
                                                                                                               "").strip().replace(
                " ", "_")

        clean_hood = re.sub(r'[\\/*?:"<>|]', '', neighborhood).strip('_')
        clean_price = re.sub(r'[\\/*?:"<>|]', '', price).strip('_')
        folder_name = f"{clean_hood}_{clean_price}"
        os.makedirs(folder_name, exist_ok=True)

        # Намиране на линковете на снимките
        image_urls = []
        for tag in soup.find_all('img'):
            src = tag.get('src') or tag.get('data-src')
            if src and "photos" in src:
                if any(x in src.lower() for x in ["logo", "banner", "icon", "adv"]): continue
                full_url = "https:" + src if src.startswith("//") else (
                    "https://imot.bg" + src if src.startswith("/") else src)

                # Замяна на миниатюрите с оригинални големи снимки
                full_url = full_url.replace("/mini/", "/images/").replace("/small/", "/images/")
                if full_url not in image_urls:
                    image_urls.append(full_url)
                    if len(image_urls) == 25: break  # Лимит до 25 снимки

        if not image_urls:
            status_label.config(text="❌ Не бяха намерени снимки.")
            start_button.config(state=tk.NORMAL)
            return

        total_pics = len(image_urls)
        status_label.config(text=f"📸 Намерени {total_pics} снимки. Изтегляне...")
        progress_bar["maximum"] = total_pics
        success_count = 0

        for idx, img_url in enumerate(image_urls):
            try:
                response = session.get(img_url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://imot.bg"},
                                       timeout=15)
                if response.status_code == 200 and len(response.content) > 20000:
                    temp_file = f"temp_raw_{idx}.jpg"
                    with open(temp_file, 'wb') as f:
                        f.write(response.content)

                    smart_remove_red_text_and_brand(temp_file, LOGO_PATH,
                                                    os.path.join(folder_name, f"branded_photo_{success_count + 1}.jpg"))
                    if os.path.exists(temp_file): os.remove(temp_file)

                    success_count += 1
                    progress_bar["value"] = success_count
                    status_label.config(text=f"⏳ Обработена снимка {success_count}/{total_pics}")
                    root.update_idletasks()
            except Exception as e:
                pass

        status_label.config(text="🎉 Готово!")
        os.startfile(os.path.abspath(folder_name))
        messagebox.showinfo("Успех", f"Успешно обработени {success_count} снимки!\nПапката беше отворена.")
    except Exception as e:
        messagebox.showerror("Грешка", f"Проблем: {e}")
    start_button.config(state=tk.NORMAL)


def start_process():
    url = url_entry.get().strip()
    if not url or "imot.bg" not in url:
        messagebox.showwarning("Внимание", "Моля, въведете валиден линк от imot.bg!")
        return
    start_button.config(state=tk.DISABLED)
    progress_bar["value"] = 0
    threading.Thread(target=run_downloader, args=(url, status_label, progress_bar, start_button), daemon=True).start()


def paste_text():
    try:
        url_entry.delete(0, tk.END)  # Почиства старото съдържание преди поставяне
        url_entry.insert(tk.INSERT, root.clipboard_get())
    except:
        pass


# СЪЗДАВАНЕ НА ИНТЕРФЕЙСА (GUI)
root = tk.Tk()
root.title("AV Partners - Imot Downloader")
root.geometry("550x240")
root.resizable(False, False)
ttk.Style().theme_use("clam")

frame = ttk.Frame(root, padding="20")
frame.pack(fill=tk.BOTH, expand=True)

ttk.Label(frame, text="Поставете линк към обявата от imot.bg:", font=("Helvetica", 11, "bold")).pack(anchor=tk.W,
                                                                                                     pady=(0, 5))
url_entry = ttk.Entry(frame, width=60, font=("Helvetica", 10))
url_entry.pack(fill=tk.X, pady=(0, 15))
url_entry.focus()

# Клавишни комбинации за клавиатура
url_entry.bind("<Control-v>", lambda e: paste_text() or "break")
url_entry.bind("<Control-V>", lambda e: paste_text() or "break")

# Контекстно меню (Десен бутон на мишката)
context_menu = tk.Menu(root, tearoff=0)
context_menu.add_command(label="Постави (Paste)", command=paste_text)
url_entry.bind("<Button-3>", lambda e: context_menu.tk_popup(e.x_root, e.y_root))

# Бутони и контроли за статус
start_button = ttk.Button(frame, text="Свали и Брандирай Снимки", command=start_process)
start_button.pack(fill=tk.X, pady=(0, 15))

progress_bar = ttk.Progressbar(frame, orient="horizontal", mode="determinate")
progress_bar.pack(fill=tk.X, pady=(0, 5))

status_label = ttk.Label(frame, text="Програмата е готова за работа.", font=("Helvetica", 9, "italic"),
                         foreground="gray")
status_label.pack(anchor=tk.W)

root.mainloop()
