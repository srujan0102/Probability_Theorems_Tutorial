def addition_theorem(p_a, p_b, p_a_and_b=0):
    return p_a + p_b - p_a_and_b

# Sample test
if __name__ == "__main__":
    print("P(A or B):", addition_theorem(0.5, 0.3, 0.1))
