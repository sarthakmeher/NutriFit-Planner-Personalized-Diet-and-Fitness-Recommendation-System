
# NutriFit Planner – Personalized Diet and Fitness Recommendation System

NutriFit Planner is a Python-based desktop application that helps users understand their Body Mass Index (BMI) and receive diet and fitness recommendations based on their health-related inputs.

The application calculates BMI, identifies the corresponding BMI category, and generates suggested nutrition targets, meal plans, exercise recommendations, and hydration guidance. Users can also receive their generated recommendations through email.

## Features

- **BMI Calculator:** Calculates BMI using height and weight.
- **BMI Classification:** Categorizes BMI into Underweight, Normal Weight, Overweight, and Obese.
- **Nutrition Recommendations:** Estimates daily calorie, protein, fat, and carbohydrate requirements.
- **Personalized Diet Plans:** Provides vegetarian and non-vegetarian meal suggestions.
- **Exercise Recommendations:** Suggests exercise guidance based on BMI category.
- **Hydration Recommendations:** Provides daily water intake guidance.
- **Email Integration:** Sends generated recommendations to the user's email address.
- **Desktop GUI:** Simple graphical interface built using Tkinter.

## Technologies Used

- Python
- Tkinter
- Pillow (PIL)
- SMTP
- Python Email Libraries

## Project Structure

```text
NutriFit-Planner-Personalized-Diet-and-Fitness-Recommendation-System/
│
├── sarthakfinal.py
├── NutriFit Planner.png
├── requirements.txt
└── README.md
```

## How It Works

1. The user enters personal information such as name, age, height, and weight.
2. The application calculates BMI using height and weight.
3. The BMI value is classified into a corresponding category.
4. Based on the category and selected diet preference, the application generates:
   - Daily nutrition estimates
   - Suggested meal plans
   - Exercise recommendations
   - Hydration guidance
5. The generated recommendations can be sent to the user's email address.

## BMI Calculation

The application uses the following formula:

**BMI = Weight (kg) / Height (m)²**

BMI categories used by the application:

| BMI Range | Category |
|---|---|
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal Weight |
| 25 – 29.9 | Overweight |
| 30 and above | Obese |

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sarthakmeher/NutriFit-Planner-Personalized-Diet-and-Fitness-Recommendation-System.git
```

### 2. Navigate to the Project Directory

```bash
cd NutriFit-Planner-Personalized-Diet-and-Fitness-Recommendation-System
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
python sarthakfinal.py
```

## Learning Outcomes

Through this project, I gained practical experience in:

- Python application development
- GUI development using Tkinter
- Implementing BMI calculations and conditional logic
- Generating rule-based recommendations
- Working with image assets using Pillow
- Integrating email functionality using SMTP
- Handling user input and validation

## Future Improvements

- Add a database to store user profiles and fitness history.
- Introduce more flexible dietary preferences and meal options.
- Improve the recommendation system using user preferences.
- Add progress tracking and BMI history visualization.
- Improve the graphical interface and user experience.
- Secure email configuration using environment variables.

## Disclaimer

This application provides general, rule-based diet and fitness suggestions for educational purposes. It is not a substitute for professional medical advice, diagnosis, or treatment. Nutrition and exercise requirements vary between individuals.

## Author

**Sarthak Meher**

- GitHub: [github.com/sarthakmeher](https://github.com/sarthakmeher)
