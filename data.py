# data.py

# ==========================================
# 1. Topics Data for Genetic Algorithm
# ==========================================
TOPICS = {
    0: "Variables",
    1: "Conditions",
    2: "Loops",
    3: "Functions",
    4: "OOP (Object Oriented Programming)"
}

# ==========================================
# 2. Synthetic Dataset for Neural Network
# Features: [Score, Response_Time, Errors, Attempts]
# Labels: 0 = Beginner, 1 = Intermediate, 2 = Advanced
# ==========================================
X_TRAIN = [
    [30, 90, 8, 3], # Beginner
    [45, 80, 6, 3], # Beginner
    [65, 50, 4, 2], # Intermediate
    [75, 45, 3, 2], # Intermediate
    [90, 20, 1, 1], # Advanced
    [95, 15, 0, 1], # Advanced
    [55, 60, 5, 2], # Intermediate
    [20, 110, 9, 4] # Beginner
]

Y_TRAIN = [0, 0, 1, 1, 2, 2, 1, 0]

LEVEL_LABELS = {
    0: "Beginner",
    1: "Intermediate",
    2: "Advanced"
}