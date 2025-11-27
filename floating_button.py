import sys
import tkinter as tk
import requests
import threading
import time

# --- CONFIG ---
PI_IP = "192.168.1.32"
PORT = 5050

# --- Send HTTP request in background ---
def send_request(endpoint):
    def _run():
        try:
            url = f"http://{PI_IP}:{PORT}/sound/{endpoint}"
            requests.get(url, timeout=5)
            print(f"✅ Sent request: {url}")
            time.sleep(10)
        except Exception as e:
            print(f"❌ Failed to send {endpoint}:", e)
    threading.Thread(target=_run, daemon=True).start()

# --- GUI setup ---
root = tk.Tk()
root.overrideredirect(True)       # remove title bar
root.attributes("-topmost", True) # always on top
root.attributes("-alpha", 0.9)    # slight transparency
root.configure(bg="#2c2f33")      # modern dark background

# --- Menu state ---
menu_expanded = False

# --- Make the window draggable ---
x_offset = y_offset = 0

def start_move(event):
    global x_offset, y_offset
    x_offset = event.x
    y_offset = event.y

def do_move(event):
    x = event.x_root - x_offset
    y = event.y_root - y_offset
    root.geometry(f"+{x}+{y}")

root.bind("<Button-1>", start_move)
root.bind("<B1-Motion>", do_move)

# --- Cooldown system ---
cooldown = False

def with_cooldown(func):
    def wrapper(*args, **kwargs):
        global cooldown
        if cooldown:
            print("⏳ Please wait for cooldown...")
            return
        cooldown = True
        func(*args, **kwargs)
        def reset_cooldown():
            global cooldown
            time.sleep(10)
            cooldown = False
            print("✅ Cooldown finished, button active again.")
        threading.Thread(target=reset_cooldown, daemon=True).start()
    return wrapper

# --- Hover effects for action buttons ---
def on_enter(e):
    e.widget['background'] = '#3ba55d' if e.widget == btn_open else '#e55353'

def on_leave(e):
    e.widget['background'] = '#2ecc71' if e.widget == btn_open else '#ff4c4c'

# --- Toggle menu ---
def toggle_menu():
    global menu_expanded
    menu_expanded = not menu_expanded
    
    if menu_expanded:
        # Expand: show buttons
        btn_open.pack(ipadx=10, ipady=5, padx=10, pady=(80, 5), fill="x")
        btn_close.pack(ipadx=10, ipady=5, padx=10, pady=5, fill="x")
        btn_cb.pack(ipadx=10, ipady=5, padx=10, pady=5, fill="x")
        btn_esp.pack(ipadx=10, ipady=5, padx=10, pady=5, fill="x")
        btn_panne_caisse.pack(ipadx=10, ipady=5, padx=10, pady=10, fill="x")

        root.geometry(f"180x550+{root.winfo_x() - 130}+{root.winfo_y()}")
    else:
        # Collapse: hide buttons
        btn_open.pack_forget()
        btn_close.pack_forget()
        btn_cb.pack_forget()
        btn_esp.pack_forget()
        btn_panne_caisse.pack_forget()

        root.geometry(f"70x70+{root.winfo_x() + 130}+{root.winfo_y()}")

# --- Burger button ---
burger_btn = tk.Button(
    root, text="☰", font=("Segoe UI", 24, "bold"),
    bg="#7289da", fg="white", activebackground="#5b6eae",
    relief="flat", bd=0, cursor="hand2", command=toggle_menu
)
burger_btn.pack(fill="both", expand=True)

# Hover effect for burger
def on_enter_burger(e):
    burger_btn['background'] = '#5b6eae'

def on_leave_burger(e):
    burger_btn['background'] = '#7289da'

burger_btn.bind("<Enter>", on_enter_burger)
burger_btn.bind("<Leave>", on_leave_burger)

# --- Original buttons (initially hidden) ---
btn_open = tk.Button(
    root, text="🔓 Ouvrir", font=("Segoe UI", 14, "bold"),
    bg="#2ecc71", fg="white", activebackground="#27ae60",
    relief="flat", bd=0, padx=15, pady=10, cursor="hand2"
)

btn_close = tk.Button(
    root, text="🔒 Fermer", font=("Segoe UI", 14, "bold"),
    bg="#ff4c4c", fg="white", activebackground="#c0392b",
    relief="flat", bd=0, padx=15, pady=10, cursor="hand2"
)

# --- NEW BUTTONS (Styled like mockups) ---
btn_cb = tk.Button(
    root, text="Juste CB", font=("Segoe UI", 14, "bold"),
    bg="#8e44ad", fg="white", activebackground="#71368a",
    relief="flat", bd=0, padx=15, pady=10, cursor="hand2"
)

btn_esp = tk.Button(
    root, text="Juste ESP", font=("Segoe UI", 14, "bold"),
    bg="#8e44ad", fg="white", activebackground="#71368a",
    relief="flat", bd=0, padx=15, pady=10, cursor="hand2"
)

btn_panne_caisse = tk.Button(
    root, text="⚠️ Panne caisses", font=("Segoe UI", 14, "bold"),
    bg="#f39c12", fg="white", activebackground="#c67f0a",
    relief="flat", bd=0, padx=15, pady=10, cursor="hand2"
)

# --- Apply hover + cooldown + request actions ---
btn_open.configure(command=with_cooldown(lambda: send_request("open1")))
btn_close.configure(command=with_cooldown(lambda: send_request("close1")))
btn_cb.configure(command=with_cooldown(lambda: send_request("cb_only1")))
btn_esp.configure(command=with_cooldown(lambda: send_request("esp_only1")))
btn_panne_caisse.configure(command=with_cooldown(lambda: send_request("panne_caisse")))

# Bind hover effects
btn_open.bind("<Enter>", on_enter)
btn_open.bind("<Leave>", on_leave)
btn_close.bind("<Enter>", on_enter)
btn_close.bind("<Leave>", on_leave)
btn_cb.bind("<Enter>", lambda e: btn_cb.configure(bg="#71368a"))
btn_cb.bind("<Leave>", lambda e: btn_cb.configure(bg="#8e44ad"))
btn_esp.bind("<Enter>", lambda e: btn_esp.configure(bg="#71368a"))
btn_esp.bind("<Leave>", lambda e: btn_esp.configure(bg="#8e44ad"))
btn_panne_caisse.bind("<Enter>", lambda e: btn_panne_caisse.configure(bg="#c67f0a"))
btn_panne_caisse.bind("<Leave>", lambda e: btn_panne_caisse.configure(bg="#f39c12"))

# --- Position in top-right initially ---
root.update_idletasks()
screen_w = root.winfo_screenwidth()
screen_h = root.winfo_screenheight()
root.geometry(f"70x70+{screen_w - 90}+20")

if __name__ == '__main__':
    root.mainloop()
