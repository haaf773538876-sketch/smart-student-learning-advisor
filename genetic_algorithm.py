# genetic_algorithm.py
import pygad
import numpy as np
from data import TOPICS

def get_best_learning_path(difficulty_label):
    """
    [Academic Concept]:
    - Chromosome: An array representing the sequence of topics [0, 1, 2, 3, 4]
    - Gene: A single topic index.
    - Fitness Function: Evaluates how close the chromosome is to the ideal path.
    - Generations, Mutation, Crossover: Handled by PyGAD.
    """
    
    # تحديد المسار المثالي بناءً على مستوى الصعوبة
    # Easy: يبدأ بالأساسيات ويمشي بالترتيب
    # Hard: يبدأ بالمواضيع المتقدمة لتنشيط العقل أو المراجعة السريعة
    ideal_paths = {
        'Easy': [0, 1, 2, 3, 4],     # Variables -> Conditions -> Loops -> Functions -> OOP
        'Medium': [0, 2, 1, 3, 4],   # تقديم الـ Loops قليلاً
        'Hard': [4, 3, 2, 1, 0]      # مسار عكسي يتحدى الطالب المتقدم (OOP أولاً)
    }
    
    ideal_sequence = ideal_paths.get(difficulty_label, [0, 1, 2, 3, 4])

    # دالة الصلاحية (Fitness Function)
    def fitness_function(ga_instance, solution, solution_idx):
        # كلما كان الترتيب أقرب للمسار المثالي، كانت الصلاحية أعلى
        difference = np.sum(np.abs(np.array(solution) - np.array(ideal_sequence)))
        fitness = 100 - difference # أعلى قيمة للصلاحية هي 100
        return fitness

    # إعداد الخوارزمية الجينية
    ga_instance = pygad.GA(
        num_generations=30,
        num_parents_mating=4,
        fitness_func=fitness_function,
        sol_per_pop=10,                 # Population size
        num_genes=5,                    # عدد المواضيع (Chromosome Length)
        gene_type=int,
        gene_space=[0, 1, 2, 3, 4],     # الجينات المتاحة
        allow_duplicate_genes=False,    # يمنع تكرار نفس الدرس في المسار
        mutation_probability=0.1        # نسبة الطفرة
    )

    # التشغيل
    ga_instance.run()

    # الحصول على أفضل حل (Best Chromosome)
    best_solution, best_solution_fitness, _ = ga_instance.best_solution()
    
    # تحويل الأرقام (Genes) إلى أسماء دروس
    best_path_names = [TOPICS[gene] for gene in best_solution]
    return best_path_names