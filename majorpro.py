from tkinter import *
from tkinter import ttk, messagebox
import pyttsx3
import threading


# Step 1: Define city-wise average rate (₹/sqft)

city_rate = {
    'Mumbai': 25000,
    'Delhi': 18000,
    'Bangalore': 12000,
    'Hyderabad': 8000,
    'Chennai': 9000,
    'Kolkata': 7000,
    'Pune': 10000,
    'Jaipur': 5000,
    'Ahmedabad': 6000,
    'Lucknow': 5500
}


# Step 2: Price Prediction Logic

def predict_price(location, area, bhk):
    rate = city_rate.get(location, 8000)
    price = area * rate * (1 + 0.1 * (bhk - 1))
    return price


# Step 3: Voice Function 

def speak(text):
    """Speak text in a background thread with a new engine each time."""
    def run_voice():
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 165)
            engine.setProperty('volume', 1.0)
            voices = engine.getProperty('voices')
            engine.setProperty('voice', voices[1].id)  # Female voice (index 1)
            engine.say(text)
            engine.runAndWait()
            engine.stop()
        except Exception as e:
            print("Speech error:", e)
    threading.Thread(target=run_voice, daemon=True).start()

# Step 4: Show Prediction + Parallel Voice

def show_prediction():
    try:
        loc = location_var.get()
        if not loc:
            raise ValueError("Please select a city.")

        area = float(area_var.get())
        if area <= 0:
            raise ValueError("Area must be a positive number.")

        bhk = int(bhk_var.get())
        if bhk <= 0:
            raise ValueError("BHK must be a positive integer.")

        price = predict_price(loc, area, bhk)
        price_in_lakhs = price / 100000
        result_text = f"🏠 Estimated Price: ₹{price_in_lakhs:,.2f} Lakhs"

        # Speak and show simultaneously
        speak(f"The estimated price is {price_in_lakhs:.2f} lakhs in {loc}.")
        messagebox.showinfo("Predicted Price", result_text)

    except ValueError as ve:
        messagebox.showerror("Input Error", str(ve))
        speak("Please enter valid inputs.")
    except Exception as e:
        messagebox.showerror("Error", str(e))
        speak("An error occurred while predicting.")


# Step 5: GUI Design

root = Tk()
root.title("🏠 Real Estate Price Predictor (India)")
root.geometry("460x420")
root.config(bg="#f5f5f5")

Label(root, text="Real Estate Price Predictor (India)", font=("Helvetica", 16, "bold"), bg="#f5f5f5").pack(pady=10)

Label(root, text="Select Location (City):", bg="#f5f5f5", font=("Arial", 10)).pack()
location_var = StringVar()
city_box = ttk.Combobox(root, textvariable=location_var, values=list(city_rate.keys()), state="readonly")
city_box.pack(pady=5)

Label(root, text="Enter Area (in sqft):", bg="#f5f5f5", font=("Arial", 10)).pack()
area_var = StringVar()
Entry(root, textvariable=area_var).pack(pady=5)

Label(root, text="Enter BHK:", bg="#f5f5f5", font=("Arial", 10)).pack()
bhk_var = StringVar()
Entry(root, textvariable=bhk_var).pack(pady=5)

Button(root, text="Predict Price", command=show_prediction,
       bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=18).pack(pady=20)

Label(root, text="*Prices are approximate, based on city-wise avg rates",
      bg="#f5f5f5", fg="#777", font=("Arial", 8)).pack(side=BOTTOM, pady=10)

root.mainloop()
