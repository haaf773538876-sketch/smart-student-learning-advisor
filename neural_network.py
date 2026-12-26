# neural_network.py
from sklearn.neural_network import MLPClassifier
from data import X_TRAIN, Y_TRAIN, LEVEL_LABELS
import warnings

# إخفاء التحذيرات الخاصة بالتدريب لتنظيف الشاشة
warnings.filterwarnings("ignore")

def train_and_predict_level(student_data):
    """
    [Academic Concept]: 
    - Input Layer: 4 Features (Score, Time, Errors, Attempts)
    - Hidden Layer: 1 layer with 8 neurons.
    - Activation Function: ReLU
    - Output Layer: 3 Classes (Beginner, Intermediate, Advanced)
    """
    # بناء الشبكة العصبية
    nn_model = MLPClassifier(
        hidden_layer_sizes=(8,), 
        activation='relu', 
        max_iter=1000, 
        random_state=42
    )
    
    # التدريب (Training Phase)
    nn_model.fit(X_TRAIN, Y_TRAIN)
    
    # التوقع (Prediction Phase)
    prediction = nn_model.predict([student_data])[0]
    
    return prediction, LEVEL_LABELS[prediction]