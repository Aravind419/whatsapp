import tkinter as tk
from tkinter import messagebox
import pywhatkit as kit
import datetime
import threading

def schedule_message():
    # Retrieve data from UI inputs
    phone = phone_entry.get().strip()
    msg = message_entry.get().strip()
    
    try:
        # 1. Validate Delay (Must be at least 2 minutes)
        delay = int(delay_entry.get())
        if delay < 2:
            messagebox.showwarning("Input Error", "Delay must be 2 minutes or more for reliability! ⏳")
            return
            
        # 2. Validate Phone Number (Basic check for '+' and length)
        if not phone.startswith("+") or len(phone) < 10:
            messagebox.showerror("Input Error", "Please enter a valid phone number with country code (e.g., +91...) 📞")
            return

        if not msg:
            messagebox.showwarning("Input Error", "Message body cannot be empty! 💬")
            return

        # 3. Calculate future time
        now = datetime.datetime.now()
        scheduled_time = now + datetime.timedelta(minutes=delay)
        target_hour = scheduled_time.hour
        target_min = scheduled_time.minute

        # Inform the user and start the thread
        status_label.config(text=f"Status: Scheduled for {target_hour:02d}:{target_min:02d}...", fg="blue")
        
        # We use a thread so the UI doesn't "Not Responding" while waiting
        threading.Thread(target=send_logic, args=(phone, msg, target_hour, target_min), daemon=True).start()

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number for minutes. 🔢")

def send_logic(phone, msg, hour, minute):
    try:
        # The core pywhatkit call
        kit.sendwhatmsg(phone, msg, hour, minute, wait_time=15, tab_close=True, close_time=3)
        status_label.config(text="Status: Message Task Finished ✅", fg="green")
    except Exception as e:
        messagebox.showerror("System Error", f"An unexpected error occurred: {e} ❌")
        status_label.config(text="Status: Error Occurred", fg="red")

# --- UI SETUP ---
root = tk.Tk()
root.title("WhatsApp Scheduler Pro 📱")
root.geometry("400x350")
root.resizable(False, False)

# Styling/Labels
tk.Label(root, text="WhatsApp Automation", font=("Arial", 14, "bold")).pack(pady=10)

tk.Label(root, text="Phone Number (with +code):").pack()
phone_entry = tk.Entry(root, width=30)
phone_entry.insert(0, "+91") # Default prefix
phone_entry.pack(pady=5)

tk.Label(root, text="Message:").pack()
message_entry = tk.Entry(root, width=30)
message_entry.pack(pady=5)

tk.Label(root, text="Delay (Minutes - Min 2):").pack()
delay_entry = tk.Entry(root, width=10)
delay_entry.insert(0, "2")
delay_entry.pack(pady=5)

send_button = tk.Button(root, text="Schedule Message 📅", command=schedule_message, bg="#25D366", fg="white", font=("Arial", 10, "bold"))
send_button.pack(pady=20)

status_label = tk.Label(root, text="Status: Waiting for input...", font=("Arial", 9, "italic"))
status_label.pack(pady=10)

root.mainloop()