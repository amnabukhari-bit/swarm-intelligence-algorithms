import random
import matplotlib.pyplot as plt

# ==========================================
# 1. SETUP & INITIALIZATION
# ==========================================

# Replace 21 with the numeric part of your own roll number
random.seed(7)  #

def f(x):
    return (x - 7) ** 2 + 4           # The quadratic objective function we're minimizing

def fitness(x):
    return 1 / (1 + f(x))             # Higher fitness = closer to the minimum[cite: 1]

sources = [random.uniform(0, 14) for _ in range(5)] # Initialize 5 random food sources[cite: 1]
trials = [0 for _ in range(5)]       # Tracks consecutive failed improvements per source[cite: 1]
limit = 8                            # Threshold: abandon a food source after this many failed tries[cite: 1]
iterations = 40                      # Total optimization iterations[cite: 1]

# Lists to store historical data for visualization
history_sources = []
history_best = []

# Record the initial state before iterations start
history_sources.append(list(sources))
history_best.append(min(sources, key=f))

# ==========================================
# 2. OPTIMIZATION LOOP (Employed -> Scout)
# ==========================================

for it in range(iterations):
    # Employed bee phase: exploit local neighborhood[cite: 1]
    for i in range(5):                        
        k = random.choice([j for j in range(5) if j != i]) # Pick a different neighbor source[cite: 1]
        
        # Generate a candidate solution moving toward/away from source k[cite: 1]
        candidate = sources[i] + random.uniform(-1, 1) * (sources[i] - sources[k]) 
        
        if fitness(candidate) > fitness(sources[i]):
            sources[i], trials[i] = candidate, 0      # Improvement found: keep position, reset trial count[cite: 1]
        else:
            trials[i] = trials[i] + 1                 # No improvement: increment trial counter[cite: 1]
            
    # Scout bee phase: escape local traps[cite: 1]
    for i in range(5):                        
        if trials[i] > limit:
            sources[i] = random.uniform(0, 14)   # Limit exceeded: abandon stale source, explore at random[cite: 1]
            trials[i] = 0                         # Reset trial counter for the new position[cite: 1]
            
    # Record current iteration states for plotting
    history_sources.append(list(sources))
    history_best.append(min(sources, key=f))

# Print final results to console
best_solution = min(sources, key=f)
print(f"Final Food Sources: {sources}")
print(f"Best x found: {best_solution:.4f}")
print(f"Minimum f(x) value: {f(best_solution):.4f}")

# ==========================================
# 3. VISUALIZATION (Matching Lab Slide Graph)
# ==========================================

iterations_range = range(iterations + 1)

plt.figure(figsize=(10, 6))

# Plot trajectories for each individual food source
for source_idx in range(5):
    source_trajectory = [history_sources[it][source_idx] for it in iterations_range]
    plt.plot(iterations_range, source_trajectory, label=f"Food source {source_idx + 1}", alpha=0.7)

# Plot the best source and the true minimum line
plt.plot(iterations_range, history_best, label="Best source x", color="black", linewidth=2.5)
plt.axhline(y=7, color="goldenrod", linestyle="--", linewidth=2, label="true minimum, x = 7")

# Graph labels and formatting
plt.xlabel("Iteration", fontsize=12)
plt.ylabel("x position", fontsize=12)
plt.title("Artificial Bee Colony (ABC) Optimization Trajectory", fontsize=14)
plt.legend(loc="upper right")
plt.grid(True, linestyle=":", alpha=0.6)
plt.tight_layout()

# Display the interactive plot window
plt.show()
