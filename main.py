# main.py
from neural_network import train_and_predict_level
from fuzzy_logic import calculate_difficulty
from genetic_algorithm import get_best_learning_path

def main():
    print("==================================================")
    print("        SMART STUDENT LEARNING ADVISOR")
    print("==================================================")

    # 1. Basic Error Handling & Input Validation
    try:
        score = float(input("Enter Score (0-100): "))
        if not (0 <= score <= 100): raise ValueError("Score must be between 0 and 100.")
        
        response_time = float(input("Enter Response Time (in seconds): "))
        if response_time < 0: raise ValueError("Time cannot be negative.")
        
        errors = int(input("Enter Number of Errors (0-20): "))
        if errors < 0: raise ValueError("Errors cannot be negative.")
        
        attempts = int(input("Enter Number of Attempts: "))
        if attempts <= 0: raise ValueError("Attempts must be at least 1.")
        
    except ValueError as e:
        print(f"\n[Input Error]: {e}")
        print("Please restart the program and enter valid numbers.")
        return

    student_data = [score, response_time, errors, attempts]

    print("\nProcessing...\n")

    # 2. Neural Network Phase
    print("----- [Phase 1] Neural Network -----")
    level_code, level_name = train_and_predict_level(student_data)
    print(f"Predicted Student Level: {level_name}")

    # 3. Fuzzy Logic Phase
    print("\n----- [Phase 2] Fuzzy Logic -----")
    # نمرر الـ score والـ errors للمنطق الضبابي
    diff_score, diff_label = calculate_difficulty(score, errors)
    print(f"Calculated Difficulty Score: {diff_score:.2f} / 100")
    print(f"Recommended Difficulty: {diff_label}")

    # 4. Genetic Algorithm Phase
    print("\n----- [Phase 3] Genetic Algorithm -----")
    best_path = get_best_learning_path(diff_label)
    print("Best Learning Path (Chromosome):")
    for i, topic in enumerate(best_path, 1):
        print(f"  {i}. {topic}")
        
    print("\n==================================================")

if __name__ == "__main__":
    main()