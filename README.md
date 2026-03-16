# Advanced Quadratic Knapsack Solver for TIG

## Overview

This is an advanced optimization algorithm for the TIG (The Innovation Game) Quadratic Knapsack Problem challenge. It combines multiple state-of-the-art optimization techniques to find high-quality solutions.

## Problem Description

The Quadratic Knapsack Problem (QKP) is a variant where:
- Each item has a weight and value
- **Pairs of items have interaction values** (positive synergies)
- Goal: Maximize total value (individual + interaction) while staying under weight capacity

TIG frames this as a "team formation" problem where participants have shared projects, and Jaccard similarity determines interaction values.

## Algorithm Design

### Multi-Phase Optimization Strategy

#### Phase 1: Interaction-Aware Greedy Construction
- **Enhancement over baseline**: Calculates marginal value including ALL current interactions
- Standard greedy uses static ratios; ours dynamically updates as items are added
- Complexity: O(n²) but produces much better initial solutions

#### Phase 2: Simulated Annealing (Global Search)
- **Temperature-based probabilistic search** to escape local optima
- Operations: swap (replace item), flip (add/remove)
- Adaptive temperature schedule: T₀=1000, α=0.995
- Accepts worse solutions with probability e^(ΔE/T) to explore search space

#### Phase 3: Advanced Tabu Search (Local Optimization)
- **Memory-based local search** with tabu list to avoid cycling
- Tabu tenure: 7 iterations (prevents recently swapped items from immediate reversal)
- **Aspiration criterion**: Accepts tabu moves if they beat best-known solution
- **Diversification**: Random perturbation after 30 iterations without improvement
- Complexity: O(n² × iterations)

#### Phase 4: Final Refinement
- Another round of Simulated Annealing with reduced iterations
- Polishes the solution found by Tabu Search

### Key Innovations

1. **Dynamic Marginal Value Calculation**
   ```python
   marginal_value = individual_value + Σ(interactions with current solution)
   ```
   This is computed on-the-fly during greedy construction, unlike baseline's static preprocessing.

2. **Hybrid Metaheuristic Approach**
   - SA provides global exploration (avoids getting stuck)
   - Tabu provides intensive local exploitation
   - Together they balance exploration vs exploitation

3. **Interaction-First Design**
   - Since individual values are often 0 (team formation), algorithm prioritizes interaction maximization
   - Precomputes interaction sums for O(1) lookups

## Results

### Test Performance (50 items, 50% budget)

| Metric | Value |
|--------|-------|
| Baseline (Greedy + Tabu) | 5,139 |
| **Advanced Algorithm** | **5,472** |
| **Improvement** | **+6.48%** |
| Items Selected | 33 items |
| Valid Solution | ✅ Yes |

### Complexity Analysis

- **Time**: O(n² × I) where I = total iterations (~1000)
- **Space**: O(n²) for interaction matrix
- **Typical runtime**: 1-5 seconds for n=50-200

## Files

- `knapsack_solver.py` - Main algorithm implementation
- `test_tig_instance.py` - Realistic TIG instance generator
- `quick_test.py` - Fast validation test
- `README.md` - This file

## Usage

### Quick Test
```bash
python3 quick_test.py
```

### Comprehensive Benchmark
```bash
python3 test_tig_instance.py
```

### Use in Code
```python
from knapsack_solver import AdvancedKnapsackSolver, KnapsackInstance

# Create instance
instance = KnapsackInstance(...)

# Solve
solver = AdvancedKnapsackSolver(instance)
solution, value = solver.solve()
```

## Next Steps for TIG Integration

1. **Port to Rust** (TIG requirement)
   - Use `tig-challenges` crate interface
   - Implement `solve_challenge()` function
   - Call `save_solution()` during optimization

2. **Hyperparameter Tuning**
   - SA temperature schedule (current: T₀=1000, α=0.995)
   - Tabu tenure (current: 7)
   - Iteration counts per phase
   - Can use TIG's hyperparameter framework

3. **Advanced Enhancements**
   - **Path relinking**: Connect best solutions found
   - **Population-based approaches**: Genetic algorithm integration
   - **Machine learning**: Learn problem-specific parameters
   - **Parallel search**: Multiple independent runs

4. **Performance Optimization**
   - Incremental value calculation (avoid full recalculation)
   - Sparse interaction matrix storage
   - Early termination heuristics

## Algorithm Pseudocode

```
function solve_knapsack(instance):
    # Phase 1: Greedy with dynamic interactions
    solution = []
    while can_add_items:
        best_item = argmax(marginal_value(item, solution) / weight(item))
        solution.add(best_item)
    
    # Phase 2: Global search with SA
    T = T_initial
    while T > T_min:
        neighbor = generate_neighbor(solution)  # swap or flip
        if accept(neighbor, solution, T):
            solution = neighbor
        T = T * cooling_rate
    
    # Phase 3: Local search with Tabu
    tabu_list = {}
    for iteration in range(max_iter):
        best_neighbor = None
        for each possible swap:
            if not tabu(swap) or aspiration(swap):
                if better than best_neighbor:
                    best_neighbor = swap
        
        if best_neighbor found:
            apply swap
            update tabu_list
            
        if stuck for long time:
            diversify()  # random perturbation
    
    # Phase 4: Final refinement
    solution = simulated_annealing(solution, reduced_iterations)
    
    return solution
```

## References

- TIG Foundation: https://tig.foundation
- TIG Monorepo: https://github.com/tig-foundation/tig-monorepo
- Quadratic Knapsack Problem: [Pisinger et al., 2007]
- Tabu Search: [Glover, 1989]
- Simulated Annealing: [Kirkpatrick et al., 1983]

## License

TIG Benchmarker Outbound License (compatible with TIG submission requirements)

## Author

Created for TIG algorithmic challenge
Date: March 2026
