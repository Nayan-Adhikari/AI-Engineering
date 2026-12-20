import vector_engine

vector_a = [3, 4, 5]
vector_b = [1, 2, 3]
scalar = 2

print("Addition: ", vector_engine.vector_addition(vector_a, vector_b))
print("Subtraction: ", vector_engine.vector_subtraction(vector_a, vector_b))
print("Multiplication: ", vector_engine.scalar_multiplication(vector_a, scalar))
print("Magnitude: ", vector_engine.vector_magnitude(vector_a))
print("Normalization: ", vector_engine.vector_normalization(vector_a))