"""
Generate and test with realistic TIG instances
"""

import sys
import json
import random
from knapsack_solver import AdvancedKnapsackSolver, KnapsackInstance


def generate_tig_instance(num_items: int, budget_percent: int = 50, seed: int = 42) -> KnapsackInstance:
    """
    Generate a TIG-style knapsack instance
    Mimics the TIG generation process with project-based interactions
    """
    random.seed(seed)
    
    # Generate weights (1-10)
    weights = [random.randint(1, 10) for _ in range(num_items)]
    
    # Calculate max weight
    total_weight = sum(weights)
    max_weight = int(budget_percent / 100.0 * total_weight)
    
    # No individual values (team formation problem)
    values = [0] * num_items
    
    # Generate interaction values using simplified project-based model
    # Simulate participants sharing projects
    num_projects = min(1000, num_items * 10)
    
    # Each participant gets assigned to some projects
    participant_projects = []
    for i in range(num_items):
        # Number of projects per participant (lognormal-ish distribution)
        num_participant_projects = min(random.randint(3, 15), num_projects)
        projects = set(random.sample(range(num_projects), num_participant_projects))
        participant_projects.append(projects)
    
    # Calculate Jaccard similarity for interactions
    interaction_values = [[0] * num_items for _ in range(num_items)]
    for i in range(num_items):
        for j in range(i + 1, num_items):
            projects_i = participant_projects[i]
            projects_j = participant_projects[j]
            
            intersection = len(projects_i & projects_j)
            union = len(projects_i | projects_j)
            
            if union > 0 and intersection > 0:
                jaccard = intersection / union
                value = int(jaccard * 1000)  # Scale to integer
                interaction_values[i][j] = value
                interaction_values[j][i] = value
    
    return KnapsackInstance(
        num_items=num_items,
        weights=weights,
        values=values,
        interaction_values=interaction_values,
        max_weight=max_weight
    )


def calculate_baseline_value(instance: KnapsackInstance) -> tuple:
    """
    Calculate baseline value using simple greedy approach
    (Similar to TIG baseline but simplified)
    """
    # Compute value-to-weight ratios including interactions
    ratios = []
    for i in range(instance.num_items):
        total_value = instance.values[i] + sum(instance.interaction_values[i])
        ratio = total_value / instance.weights[i]
        ratios.append((i, ratio))
    
    # Sort by ratio descending
    ratios.sort(key=lambda x: x[1], reverse=True)
    
    # Greedy selection
    solution = []
    total_weight = 0
    for item, _ in ratios:
        if total_weight + instance.weights[item] <= instance.max_weight:
            solution.append(item)
            total_weight += instance.weights[item]
    
    # Calculate value
    total_value = 0
    for item in solution:
        total_value += instance.values[item]
    for i, item_i in enumerate(solution):
        for item_j in solution[i+1:]:
            total_value += instance.interaction_values[item_i][item_j]
    
    return solution, total_value


def run_test(num_items: int, budget: int = 50):
    """Run a single test with given parameters"""
    print(f"\n{'='*70}")
    print(f"TEST: num_items={num_items}, budget={budget}%")
    print('='*70)
    
    # Generate instance
    instance = generate_tig_instance(num_items, budget)
    
    # Calculate baseline
    print("\n📊 Calculating baseline (greedy)...")
    baseline_solution, baseline_value = calculate_baseline_value(instance)
    print(f"   Baseline value: {baseline_value}")
    print(f"   Baseline items: {len(baseline_solution)}")
    
    # Run advanced solver
    print("\n🚀 Running Advanced Solver...")
    solver = AdvancedKnapsackSolver(instance)
    solution, value = solver.solve()
    
    # Calculate improvement
    improvement = (value / baseline_value - 1) * 100 if baseline_value > 0 else 0
    
    print(f"\n{'='*70}")
    print(f"RESULTS:")
    print(f"  Baseline value:  {baseline_value:,}")
    print(f"  Advanced value:  {value:,}")
    print(f"  Improvement:     {improvement:+.2f}%")
    print(f"  Items selected:  {len(solution)}")
    print(f"  Weight used:     {solver.calculate_solution_weight(solution):,}/{instance.max_weight:,}")
    print(f"  Valid solution:  {solver.is_valid_solution(solution)}")
    print('='*70)
    
    return improvement


if __name__ == "__main__":
    # Run tests with different sizes
    test_cases = [
        (50, 50),    # Small
        (100, 50),   # Medium
        (200, 50),   # Large
        (500, 50),   # Very Large
    ]
    
    improvements = []
    
    for num_items, budget in test_cases:
        improvement = run_test(num_items, budget)
        improvements.append(improvement)
    
    # Summary
    print(f"\n{'='*70}")
    print("SUMMARY")
    print('='*70)
    print(f"Average improvement: {sum(improvements)/len(improvements):+.2f}%")
    print(f"Best improvement:    {max(improvements):+.2f}%")
    print(f"Worst improvement:   {min(improvements):+.2f}%")
    print('='*70)
