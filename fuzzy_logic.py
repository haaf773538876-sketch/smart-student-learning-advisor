# fuzzy_logic.py
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def calculate_difficulty(score_val, errors_val):
    """
    [Academic Concept]:
    - Linguistic Variables: Score, Errors, Difficulty
    - Membership Functions: automf (Low, Average, Good)
    - Fuzzy Rules: IF/THEN logic
    - Defuzzification: Center of Gravity (Centroid)
    """
    # 1. تعريف المتغيرات (Antecedents & Consequents)
    score = ctrl.Antecedent(np.arange(0, 101, 1), 'score')
    errors = ctrl.Antecedent(np.arange(0, 21, 1), 'errors')
    difficulty = ctrl.Consequent(np.arange(0, 101, 1), 'difficulty')

    # 2. إنشاء دوال الانتماء (Membership Functions) تلقائياً
    score.automf(3, names=['low', 'average', 'good'])
    errors.automf(3, names=['low', 'average', 'high'])
    difficulty.automf(3, names=['easy', 'medium', 'hard'])

    # 3. بناء القواعد الضبابية (Fuzzy Rules)
    rule1 = ctrl.Rule(score['low'] & errors['high'], difficulty['easy'])
    rule2 = ctrl.Rule(score['average'] & errors['average'], difficulty['medium'])
    rule3 = ctrl.Rule(score['good'] & errors['low'], difficulty['hard'])
    rule4 = ctrl.Rule(score['low'] & errors['average'], difficulty['easy'])
    rule5 = ctrl.Rule(score['good'] & errors['high'], difficulty['medium'])

    # 4. محرك الاستدلال (Inference Engine)
    difficulty_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
    difficulty_sim = ctrl.ControlSystemSimulation(difficulty_ctrl)

    # 5. إدخال بيانات الطالب
    difficulty_sim.input['score'] = score_val
    difficulty_sim.input['errors'] = errors_val

    # 6. الحساب وإلغاء الضبابية (Defuzzification)
    difficulty_sim.compute()
    diff_score = difficulty_sim.output['difficulty']

    # تحويل الرقم إلى فئة نصية بناءً على القيمة
    if diff_score < 35:
        label = "Easy"
    elif diff_score < 65:
        label = "Medium"
    else:
        label = "Hard"

    return diff_score, label