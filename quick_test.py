"""Quick test with reduced iterations"""

from test_tig_instance import generate_tig_instance, calculate_baseline_value
from knapsack_solver import AdvancedKnapsackSolver

# Test with small instance
print("Generating small test instance...")
instance = generate_tig_instance(num_items=50, budget_percent=50, seed=42)

print("\nCalculating baseline...")
baseline_solution, baseline_value = calculate_baseline_value(instance)
print(f"Baseline: {baseline_value} (items: {len(baseline_solution)})")

print("\nRunning advanced solver (reduced iterations)...")
solver = AdvancedKnapsackSolver(instance)

# Override with fewer iterations for quick test
print("Phase 1: Greedy construction...")
solution = solver.greedy_construction_interactive()
value = solver.calculate_solution_value(solution)
print(f"  Greedy: {value}")

print("\nPhase 2: Quick SA...")
solution = solver.simulated_annealing(solution, max_iterations=100)
value = solver.calculate_solution_value(solution)
print(f"  After SA: {value}")

print("\nPhase 3: Quick Tabu...")
solution = solver.tabu_search_advanced(solution, max_iterations=50)
value = solver.calculate_solution_value(solution)
print(f"  After Tabu: {value}")

improvement = (value / baseline_value - 1) * 100 if baseline_value > 0 else 0

print(f"\n{'='*60}")
print(f"RESULTS:")
print(f"  Baseline:    {baseline_value:,}")
print(f"  Advanced:    {value:,}")
print(f"  Improvement: {improvement:+.2f}%")
print(f"  Valid:       {solver.is_valid_solution(solution)}")
print('='*60)
