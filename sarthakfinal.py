import tkinter as tk
from tkinter import messagebox
from PIL import ImageTk,Image
from PIL import Image
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(result_text):
    try:
        sender_email = "nutrifitplannerr@gmail.com"  # Your email
        sender_password = "vjeq gpzd gcfh dyyw"      # Your email password or app password
        receiver_email = entry_email.get().strip()

        # Check if email field is empty
        if not receiver_email:
            messagebox.showerror("Input Error", "Please enter a valid email address.")
            return

        # Create the email content
        message = MIMEMultipart("alternative")
        message["Subject"] = "Your Personalized Diet and Fitness Plan"
        message["From"] = sender_email
        message["To"] = receiver_email

        # The body of the email
        email_body = f"Hello {entry_name.get()},\n\nHere are your personalized recommendations:\n\n" + result_text
        part = MIMEText(email_body, "plain")
        message.attach(part)

        # Send the email via Gmail's SMTP server
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.sendmail(sender_email, receiver_email, message.as_string())

        messagebox.showinfo("Success", "Your results have been sent to your email!")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred while sending the email: {e}")

def calculate_bmi():
    try:
        # Retrieve name, age, height, and weight
        name = entry_name.get().strip()
        age = entry_age.get().strip()

        if not age.isdigit():
            messagebox.showerror("Input Error", "Please enter a valid input value for age.")
            return
        age = int(age)

        # Validate name
        if name.isdigit():
            messagebox.showerror("Input Error", "Please enter a valid name.")
            return

        # Retrieve height and weight
        height = float(entry_height.get())
        weight = float(entry_weight.get())

        if not (0 < height <= 251) or not (0 < weight <= 635):
            messagebox.showerror("Input Error", "Please enter valid height (0 - 251 cm) and weight (0 - 635 kg).")
            return

        # Retrieve diet type
        diet_type = diet_var.get()

        height_m = height / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
            recommendation = "You should aim to gain weight. Focus on a calorie surplus with balanced nutrition."
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
            recommendation = "Your weight is healthy. Focus on maintaining your weight with a balanced diet."
        elif 25 <= bmi < 29.9:
            category = "Overweight"
            recommendation = "You may want to consider losing weight. Focus on a moderate calorie deficit."
        else:
            category = "Obese"
            recommendation = "You should aim to lose weight. A significant calorie deficit with guidance may help."

        result_text = f"Your BMI: {bmi:.2f} ({category})\n{recommendation}\n"

        result_label.config(text=result_text)
        recommend_nutrition(bmi, category)
        recommend_diet(bmi, category, diet_type)
        recommend_exercise(bmi, category)
        recommend_hydration(weight)

        # Gather all results into a string for email
        final_result = result_text + "\n" + nutrition_label.cget("text") + "\n" + diet_label.cget("text") + "\n" + exercise_label.cget("text") + "\n" + hydration_label.cget("text")
        send_email(final_result)

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numerical input for height and weight.")

def recommend_nutrition(bmi, category):
    weight = float(entry_weight.get())

    if category == "Underweight":
        calories = weight * 35
        protein = weight * 1.2
        fats = weight * 0.8
        carbs = (calories - (protein * 4 + fats * 9)) / 4
    elif category == "Normal weight":
        calories = weight * 30
        protein = weight * 1.0
        fats = weight * 0.8
        carbs = (calories - (protein * 4 + fats * 9)) / 4
    elif category == "Overweight":
        calories = weight * 25
        protein = weight * 1.2 
        fats = weight * 0.7
        carbs = (calories - (protein * 4 + fats * 9)) / 4
    else:  # Obese
        calories = weight * 20
        protein = weight * 1.2
        fats = weight * 0.6
        carbs = (calories - (protein * 4 + fats * 9)) / 4

    # Display the nutrition plan
    nutrition_label.config(text=f"Recommended Daily Nutrition Plan:\n"
                                f"Calories: {calories:.2f} kcal\n"
                                f"Protein: {protein:.2f} g\n"
                                f"Fats: {fats:.2f} g\n"
                                f"Carbohydrates: {carbs:.2f} g")


def recommend_diet(bmi, category, diet_type):
    if diet_type == "Vegetarian":
        if category == "Underweight":
            diet = (
                "Underweight Vegetarian Diet Plan:\n"
                "- Breakfast: Oatmeal with nuts, seeds, and full-fat milk.\n"
                "- Snack: Peanut butter toast with a banana.\n"
                "- Lunch: Quinoa salad with chickpeas, avocado, and mixed greens.\n"
                "- Snack: Greek yogurt with honey and almonds.\n"
                "- Dinner: Stir-fried tofu with vegetables and brown rice."
            )
        elif category == "Normal weight":
            diet = (
                "Normal Weight Vegetarian Diet Plan:\n"
                "- Breakfast: Scrambled tofu with whole grain toast and avocado.\n"
                "- Snack: Apple slices with almond butter.\n"
                "- Lunch: Grilled vegetable sandwich with hummus.\n"
                "- Snack: A handful of mixed nuts.\n"
                "- Dinner: Lentil curry with brown rice and steamed broccoli."
            )
        elif category == "Overweight":
            diet = (
                "Overweight Vegetarian Diet Plan:\n"
                "- Breakfast: Low-fat yogurt with berries and chia seeds.\n"
                "- Snack: A small handful of nuts.\n"
                "- Lunch: Grilled vegetable salad with olive oil and balsamic vinegar.\n"
                "- Snack: Carrot sticks with hummus.\n"
                "- Dinner: Baked sweet potatoes with black beans and mixed veggies."
            )
        else:  # Obese
            diet = (
                "Obese Vegetarian Diet Plan:\n"
                "- Breakfast: Green smoothie with spinach, banana, and almond milk.\n"
                "- Snack: Sliced cucumber with hummus.\n"
                "- Lunch: Grilled vegetable salad with quinoa.\n"
                "- Snack: A handful of unsalted almonds.\n"
                "- Dinner: Stuffed bell peppers with quinoa and black beans."
            )
    else:  # Non-Vegetarian
        if category == "Underweight":
            diet = (
                "Underweight Non-Vegetarian Diet Plan:\n"
                "- Breakfast: Oatmeal with nuts, seeds, and eggs.\n"
                "- Snack: Peanut butter toast with a banana.\n"
                "- Lunch: Grilled chicken with avocado.\n"
                "- Snack: Yogurt with honey and almonds.\n"
                "- Dinner: Fish with sweet potatoes and olive oil."
            )
        elif category == "Normal weight":
            diet = (
                "Normal Weight Non-Vegetarian Diet Plan:\n"
                "- Breakfast: Boiled eggs with whole grain toast and avocado.\n"
                "- Snack: Apple slices with almond butter.\n"
                "- Lunch: Sandwich with mixed greens.\n"
                "- Snack: A handful of mixed nuts.\n"
                "- Dinner: Grilled chicken with brown rice and steamed vegetables."
            )
        elif category == "Overweight":
            diet = (
                "Overweight Non-Vegetarian Diet Plan:\n"
                "- Breakfast: Low-fat yogurt with berries and chia seeds.\n"
                "- Snack: A small handful of nuts.\n"
                "- Lunch: Grilled chicken salad with olive oil and balsamic vinegar.\n"
                "- Snack: Carrot sticks with hummus.\n"
                "- Dinner: Baked cod with steamed broccoli and a side of quinoa."
            )
        else:  # Obese
            diet = (
                "Obese Non-Vegetarian Diet Plan:\n"
                "- Breakfast: Green smoothie with spinach, banana, and protein powder.\n"
                "- Snack: Sliced cucumber with hummus.\n"
                "- Lunch: Grilled salmon with a leafy green salad.\n"
                "- Snack: A handful of unsalted almonds.\n"
                "- Dinner: Grilled chicken with roasted vegetables."
            )

    # Display the diet plan
    diet_label.config(text=diet)

# Function to recommend daily water intake based on weight
def recommend_hydration(weight):
    global water_goal
    # General rule: 35 ml of water per kg of body weight
    water_goal = weight * 35 / 1000  # Convert ml to liters
    hydration_label.config(text=f"Recommended Daily Water Intake: {water_goal:.2f} liters")

# Function to recommend exercise based on BMI category
def recommend_exercise(bmi, category):
    if category == "Underweight":
        exercise = (
            "Exercise Recommendation:\n"
            "- Strength training (3-4 times a week) to build muscle mass.\n"
            "- Compound movements like squats, deadlifts, and bench press.\n"
            "- Focus on short, intense workouts to avoid burning too many calories."
        )
    elif category == "Normal weight":
        exercise = (
            "Exercise Recommendation:\n"
            "- Maintain a balanced routine with 150 minutes of moderate aerobic activity.\n"
            "- Include strength training twice a week.\n"
            "- Activities like swimming, running, and yoga for flexibility and cardiovascular health."
        )
    elif category == "Overweight":
        exercise = (
            "Exercise Recommendation:\n"
            "- Start with low-impact activities like walking, cycling, or swimming.\n"
            "- Gradually increase to 150 minutes of moderate-intensity aerobic exercise.\n"
            "- Include light strength training twice a week to preserve muscle mass."
        )
    else:  # Obese
        exercise = (
            "Exercise Recommendation:\n"
            "- Begin with light, low-impact activities such as water aerobics, walking, or cycling.\n"
            "- Focus on gradually increasing activity duration, aiming for 30 minutes a day.\n"
            "- Gentle bodyweight exercises like squats and wall push-ups."
        )

    # Display the exercise plan
    exercise_label.config(text=exercise)

# Tkinter GUI setup
root = tk.Tk()
root.title("NUTRIFIT PLANNER")
root.geometry("800x800")  
root.config(bg='#fefefe')

# Add email entry
label_email = tk.Label(root, text="Email:", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_email.place(x=20, y=450)
entry_email = tk.Entry(root, font=("Arial", 18), fg='#002261', width=25,highlightthickness=1,highlightbackground='black')
entry_email.place(x=120, y=450)

#logo
img = Image.open("NutriFit Planner.png")
resized_img = img.resize((400,95))
img = ImageTk.PhotoImage(resized_img)
img_lable = tk.Label(root,image = img,bg='#fefefe')
img_lable.place(x = 20, y = 10)

# Labels and entries for height and weight input
tk.Label
label_name = tk.Label(root, text="Name:", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_name.place(x=20, y=150)
entry_name = tk.Entry(root, font=("Arial", 18), fg='#002261', width=25,highlightthickness=1,highlightbackground='black')
entry_name.place(x=120, y=150)


label_age = tk.Label(root, text="Age:", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_age.place(x=20, y=200)
entry_age = tk.Entry(root, font=("Arial", 18), fg='#002261',highlightthickness=1,highlightbackground='black')
entry_age.place(x=100, y=200)

label_height = tk.Label(root, text="Height (cm):", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_height.place(x=20, y=350)
entry_height = tk.Entry(root, font=("Arial", 18), fg='#002261',highlightthickness=1,highlightbackground='black')
entry_height.place(x=200, y=350)

label_weight = tk.Label(root, text="Weight (kg):", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_weight.place(x=20, y=400)
entry_weight = tk.Entry(root, font=("Arial", 18), fg='#002261',highlightthickness=1,highlightbackground='black')
entry_weight.place(x=200, y=400)

gender_var = tk.StringVar(value="select") 
label_gender = tk.Label(root, text="Gender:", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_gender.place(x=20, y=250)

male_radio = tk.Radiobutton(root, text="Male", variable=gender_var, value="Male", font=("Arial", 18), bg='#fefefe', fg='#002261')
male_radio.place(x=150, y=250)

female_radio = tk.Radiobutton(root, text="Female", variable=gender_var, value="Female", font=("Arial", 18), bg='#fefefe', fg='#002261')
female_radio.place(x=250, y=250)

other_radio = tk.Radiobutton(root, text="Other", variable=gender_var, value="Other", font=("Arial", 18), bg='#fefefe', fg='#002261')
other_radio.place(x=380, y=250)

# Adding Vegetarian or Non-Vegetarian radio buttons
diet_var = tk.StringVar(value="select")  
label_diet = tk.Label(root, text="Diet Type:", font=("Arial", 20), bg='#fefefe', fg='#002261')
label_diet.place(x=20, y=300)

vegetarian_radio = tk.Radiobutton(root, text="Vegetarian", variable=diet_var, value="Vegetarian", font=("Arial", 18), bg='#fefefe', fg='#002261')
vegetarian_radio.place(x=180, y=300)

non_vegetarian_radio = tk.Radiobutton(root, text="Non-Vegetarian", variable=diet_var, value="Non-Vegetarian", font=("Arial", 18), bg='#fefefe', fg='#002261')
non_vegetarian_radio.place(x=380, y=300)

# Button to calculate BMI and show recommendations
calculate_button = tk.Button(root, text="Create Diet Plan", command=calculate_bmi, font=("Arial", 18), bg='#4dff70', fg='#002261')
calculate_button.place(x=80, y=500)

# Label to display the BMI result
result_label = tk.Label(root, text="", font=("Arial", 18),bg='#fefefe',fg='#002261')
result_label.place(x=600, y=150)

# Label to display the recommended nutrition plan
nutrition_label = tk.Label(root, font=("Arial", 18), bg='#fefefe', fg='#002261')
nutrition_label.place(x=850, y=240)

# Label to display the recommended diet plan
diet_label = tk.Label(root, font=("Arial", 18), bg='#fefefe', fg='#008817')
diet_label.place(x=700, y=400)

# Label to display the exercise plan
exercise_label = tk.Label(root, font=("Arial", 18), bg='#fefefe', fg='#008817')
exercise_label.place(x=620, y=600)

# Hydration tracker section
hydration_label = tk.Label(root, text="", font=("Arial", 18), bg='#fefefe', fg='#002261')
hydration_label.place(x=750, y=210)



root.mainloop()


