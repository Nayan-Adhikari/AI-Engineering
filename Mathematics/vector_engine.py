import math

def zero_vector(vector) -> bool:
    for i in range(len(vector)):
        if vector[i]!=0:
            return False
    return True

def null_vector(vector) -> bool:
    return len(vector)==0


def vector_addition(vector_a: list[float], vector_b: list[float]) -> list:
    if null_vector(vector_a):
        raise ValueError("Empty vector can not be accepted")
    if null_vector(vector_b):
        raise ValueError("Empty vector can not be accepted")
    if len(vector_a) != len(vector_b):
        raise ValueError("Dimension must be same for two vector for performing addition operation.")
    resultant_vector = []
    for i in range(len(vector_b)):
        resultant_vector.append(vector_b[i] + vector_a[i])
    return resultant_vector

def vector_subtraction(vector_a: list[float], vector_b: list[float]) -> list:
    if null_vector(vector_a):
        raise ValueError("Empty vector can not be accepted")
    if null_vector(vector_b):
        raise ValueError("Empty vector can not be accepted")
    if len(vector_a) != len(vector_b):
        raise ValueError("Dimension must be same for two vector for performing subtraction operation.")
    resultant_vector = []
    for i in range(len(vector_b)):
        resultant_vector.append(vector_a[i] - vector_b[i])
    return resultant_vector

def scalar_multiplication(vector: list[float], scalar: float) -> list:
    if null_vector(vector):
        raise ValueError("Empty vector can not be accepted")
    resultant_vector = []
    for i in range(len(vector)):
        resultant_vector.append(vector[i] * scalar)
    return resultant_vector

def vector_magnitude(vector: list[float]) -> float:
    if null_vector(vector):
        raise ValueError("Empty vector can not be accepted")
    squared_result = 0
    for i in range(len(vector)):
        squared_result = squared_result + math.pow(vector[i],2)
    return math.sqrt(squared_result)

def vector_normalization(vector: list[float])-> list:
    if null_vector(vector):
        raise ValueError("Empty vector can not be accepted")
    if zero_vector(vector):
        raise ValueError("Normalization can't be done for zero vectors.")
    magnitude = vector_magnitude(vector)
    resultant_vector = []
    for i in range(len(vector)):
        result = vector[i] / magnitude
        resultant_vector.append(result)
    return resultant_vector