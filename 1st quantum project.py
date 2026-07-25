from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt

# -----------------------------------------------------
# STEP 1 : Create a quantum circuit
# -----------------------------------------------------
# 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# -----------------------------------------------------
# STEP 2 : Apply Hadamard Gate
# -----------------------------------------------------
# Put the qubit into superposition
qc.h(0)

# -----------------------------------------------------
# STEP 3 : Measure the qubit
# -----------------------------------------------------
qc.measure(0, 0)

# -----------------------------------------------------
# STEP 4 : Create the simulator
# -----------------------------------------------------
simulator = AerSimulator()

# -----------------------------------------------------
# STEP 5 : Execute the circuit
# -----------------------------------------------------
job = simulator.run(qc, shots=1000)

# -----------------------------------------------------
# STEP 6 : Get the results
# -----------------------------------------------------
result = job.result()

counts = result.get_counts()

# -----------------------------------------------------
# STEP 7 : Print the results
# -----------------------------------------------------
print("\nQuantum Random Number Generator")
print("--------------------------------")
print("Measurement Counts:")
print(counts)

# Find which outcome occurred more often
most_common = max(counts, key=counts.get)

print("\nMost Frequent Random Bit:", most_common)

# -----------------------------------------------------
# STEP 8 : Draw the circuit
# -----------------------------------------------------
print("\nQuantum Circuit:")
print(qc)

# -----------------------------------------------------
# STEP 9 : Draw circuit image
# -----------------------------------------------------
qc.draw(output="mpl")

plt.show()