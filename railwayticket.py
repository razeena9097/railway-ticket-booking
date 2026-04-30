import tkinter as tk
from tkinter import messagebox, ttk

class RailwaySystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Global Rail Connect")
        self.root.geometry("500x650")
        self.root.configure(bg="#f4f4f9")

        # Train Data: Name, Price, Departure, Arrival
        self.train_data = {
            "Bullet Express (Exp 101)": {"price": 150, "dep": "08:00 AM", "arr": "10:30 AM"},
            "Night Owl (Ngt 202)": {"price": 80, "dep": "11:30 PM", "arr": "05:00 AM"},
            "Coastal Cruiser (Cst 303)": {"price": 110, "dep": "10:00 AM", "arr": "02:15 PM"},
            "Mountain Trekker (Mtn 404)": {"price": 95, "dep": "06:15 AM", "arr": "11:45 AM"},
            "City Commuter (Cty 505)": {"price": 45, "dep": "05:00 PM", "arr": "06:30 PM"}
        }
        
        self.booked_tickets = []

        # --- Header ---
        tk.Label(root, text="RAILWAY RESERVATION SYSTEM", font=("Helvetica", 16, "bold"), bg="#34495e", fg="white", pady=15).pack(fill="x")

        # --- Passenger Name Section ---
        name_frame = tk.Frame(root, bg="#f4f4f9")
        name_frame.pack(pady=15)
        
        tk.Label(name_frame, text="Passenger Name:", font=("Helvetica", 10, "bold"), bg="#f4f4f9").grid(row=0, column=0, padx=5)
        self.passenger_name = tk.Entry(name_frame, font=("Helvetica", 11), width=25)
        self.passenger_name.grid(row=0, column=1, padx=5)

        # --- Train Schedule Table ---
        tk.Label(root, text="Available Trains & Timings", font=("Helvetica", 10, "bold"), bg="#f4f4f9").pack(pady=(5, 5))
        
        schedule_frame = tk.Frame(root, bg="white", bd=1, relief="solid")
        schedule_frame.pack(padx=20, pady=5)
        
        header = f"{'Train Name':<25} | {'Dep':<10} | {'Arr':<10}"
        tk.Label(schedule_frame, text=header, font=("Courier", 9, "bold"), bg="#dfe6e9").pack(fill="x")
        
        for name, info in self.train_data.items():
            row = f"{name:<25} | {info['dep']:<10} | {info['arr']:<10}"
            tk.Label(schedule_frame, text=row, font=("Courier", 9), bg="white").pack(anchor="w", padx=5)

        # --- Selection Section ---
        tk.Label(root, text="Select Your Journey:", font=("Helvetica", 10), bg="#f4f4f9").pack(pady=(20, 0))
        self.selected_train = tk.StringVar(root)
        self.selected_train.set("--- Choose a Train ---")
        
        self.train_menu = ttk.OptionMenu(root, self.selected_train, "--- Choose a Train ---", *self.train_data.keys(), command=self.update_details)
        self.train_menu.pack(pady=10)

        self.details_label = tk.Label(root, text="Select a train to view price", font=("Helvetica", 9, "italic"), bg="#f4f4f9", fg="#7f8c8d")
        self.details_label.pack()

        # --- Action Buttons ---
        btn_frame = tk.Frame(root, bg="#f4f4f9")
        btn_frame.pack(pady=20)

        tk.Button(btn_frame, text="Book Ticket", command=self.book_ticket, bg="#27ae60", fg="white", width=18, font=("Helvetica", 10, "bold"), cursor="hand2").grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Cancel Last", command=self.cancel_ticket, bg="#e74c3c", fg="white", width=18, font=("Helvetica", 10, "bold"), cursor="hand2").grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="View My Bookings", command=self.view_bookings, width=38, font=("Helvetica", 10), cursor="hand2").grid(row=1, column=0, columnspan=2, pady=5)
        tk.Button(btn_frame, text="Exit Application", command=root.quit, width=38, fg="#7f8c8d", relief="flat").grid(row=2, column=0, columnspan=2, pady=10)

    def update_details(self, selection):
        if selection in self.train_data:
            info = self.train_data[selection]
            self.details_label.config(
                text=f"Fare: ${info['price']}  |  Schedule: {info['dep']} to {info['arr']}",
                fg="#2c3e50", font=("Helvetica", 9, "bold")
            )

    def book_ticket(self):
        name = self.passenger_name.get().strip()
        train = self.selected_train.get()
        
        if not name:
            messagebox.showwarning("Input Error", "Please enter the Passenger Name.")
            return
        
        if train == "--- Choose a Train ---":
            messagebox.showwarning("Selection Error", "Please select a train from the dropdown.")
            return

        info = self.train_data[train]
        ticket_entry = {
            "name": name,
            "train": train,
            "dep": info['dep'],
            "price": info['price']
        }
        
        self.booked_tickets.append(ticket_entry)
        messagebox.showinfo("Ticket Confirmed", f"Success!\n\nPassenger: {name}\nTrain: {train}\nDeparture: {info['dep']}\nPrice: ${info['price']}")
        
        # Optional: Clear name after booking
        # self.passenger_name.delete(0, tk.END)

    def cancel_ticket(self):
        if self.booked_tickets:
            removed = self.booked_tickets.pop()
            messagebox.showinfo("Cancelled", f"Booking for {removed['name']} ({removed['train']}) has been removed.")
        else:
            messagebox.showwarning("Error", "No active bookings found.")

    def view_bookings(self):
        if not self.booked_tickets:
            messagebox.showinfo("My Bookings", "No tickets booked yet.")
        else:
            summary = "\n".join([f"• {t['name']} - {t['train']} ({t['dep']})" for t in self.booked_tickets])
            messagebox.showinfo("All Current Bookings", f"Booked Tickets:\n\n{summary}")

if __name__ == "__main__":
    root = tk.Tk()
    app = RailwaySystem(root)
    root.mainloop()