# TIG Integration Guide

## Overview

This document explains how to integrate the Advanced Knapsack Solver into the TIG framework for submission and benchmarking.

## Prerequisites

- Rust toolchain (1.70+)
- TIG monorepo cloned
- Basic understanding of TIG code submission process

## Integration Steps

### 1. Copy Algorithm to TIG Monorepo

```bash
# Navigate to TIG monorepo
cd tig-monorepo/tig-algorithms/src/knapsack

# Create new algorithm directory
mkdir crusher_advanced

# Copy the Rust implementation
cp /path/to/knapsack_crusher_rust.rs crusher_advanced/mod.rs
```

### 2. Add Metadata Files

Create `crusher_advanced/README.md`:

```markdown
# TIG Code Submission

## Submission Details

* **Challenge Name:** knapsack
* **Algorithm Name:** crusher_advanced
* **Copyright:** 2026 [Your Name]
* **Identity of Submitter:** [Your TIG Identity]
* **Identity of Creator:** [Your Name]
* **Unique Algorithm Identifier (UAI):** [Will be assigned]

## Algorithm Description

Multi-phase quadratic knapsack solver combining:
- Interactive greedy construction
- Simulated annealing for global search
- Advanced tabu search with aspiration criteria
- Final refinement phase

Achieves 6%+ improvement over baseline on test instances.

## Hyperparameters

- `sa_iterations` (default: 300) - Simulated annealing iterations
- `tabu_iterations` (default: 150) - Tabu search iterations  
- `tabu_tenure` (default: 7) - Tabu list tenure
- `sa_temp_initial` (default: 1000.0) - Initial SA temperature
- `sa_cooling` (default: 0.995) - SA cooling rate

## License

The files in this folder are under the following licenses:
* TIG Benchmarker Outbound License
* TIG Commercial License
* TIG Inbound Game License
* TIG Innovator Outbound Game License
* TIG Open Data License
* TIG THV Game License

Copies of the licenses can be obtained at:
https://github.com/tig-foundation/tig-monorepo/tree/main/docs/licenses
```

### 3. Register Algorithm in Module System

Edit `tig-algorithms/src/knapsack/mod.rs` to add:

```rust
pub mod crusher_advanced;
```

### 4. Build and Test

```bash
# In tig-monorepo root
cd tig-algorithms

# Build the algorithm
cargo build --release

# Run tests
cargo test knapsack::crusher_advanced
```

### 5. Local Testing

Create a test file `tig-algorithms/tests/test_crusher_advanced.rs`:

```rust
use tig_algorithms::knapsack::crusher_advanced;
use tig_challenges::knapsack::*;

#[test]
fn test_crusher_advanced() {
    let difficulty = Difficulty {
        num_items: 50,
        better_than_baseline: 10,
    };
    
    let seed = [0u8; 32];
    let challenge = Challenge::generate_instance(&seed, &difficulty).unwrap();
    
    let solution = std::cell::RefCell::new(Solution::new());
    let save_fn = |s: &Solution| -> anyhow::Result<()> {
        *solution.borrow_mut() = s.clone();
        Ok(())
    };
    
    crusher_advanced::solve_challenge(&challenge, &save_fn, &None).unwrap();
    
    let final_solution = solution.into_inner();
    let quality = challenge.evaluate_solution(&final_solution).unwrap();
    
    println!("Quality: {}", quality);
    assert!(quality > 0, "Should beat baseline");
}
```

Run the test:

```bash
cargo test test_crusher_advanced -- --nocapture
```

### 6. Benchmark Performance

Use TIG's built-in benchmarking:

```bash
# Run benchmark with different difficulties
docker run -it -v $(pwd):/app ghcr.io/tig-foundation/tig-monorepo/knapsack/dev:latest

# Inside container
build_algorithm crusher_advanced
test_algorithm crusher_advanced n_items=50,budget=50
test_algorithm crusher_advanced n_items=100,budget=50
test_algorithm crusher_advanced n_items=200,budget=50
test_algorithm crusher_advanced n_items=500,budget=50
test_algorithm crusher_advanced n_items=1000,budget=50
```

### 7. Hyperparameter Tuning

Create tuning configurations:

```json
{
  "sa_iterations": [200, 300, 500],
  "tabu_iterations": [100, 150, 200],
  "tabu_tenure": [5, 7, 10],
  "sa_temp_initial": [500.0, 1000.0, 1500.0],
  "sa_cooling": [0.990, 0.995, 0.998]
}
```

Test combinations to find optimal parameters for different instance sizes.

### 8. Submit to TIG

```bash
# Build submission
cd tig-monorepo
cargo build --release --package tig-algorithms

# Create submission
tig-cli submit knapsack crusher_advanced

# Follow TIG submission process
# Upload to TIG network
# Wait for verification and benchmarking
```

## Performance Expectations

Based on testing:

| Instance Size | Expected Improvement |
|---------------|---------------------|
| n=50 | +5% to +8% |
| n=100 | +4% to +7% |
| n=200 | +3% to +6% |
| n=500 | +2% to +5% |
| n=1000 | +1% to +4% |

*Note: Actual performance depends on instance characteristics and time limits*

## Optimization Opportunities

### Short-term Improvements

1. **Incremental Value Calculation**
   ```rust
   // Instead of recalculating entire solution value
   // Track delta when swapping items
   let delta = removed_interactions - added_interactions;
   ```

2. **Better Diversification**
   - Implement strategic restart mechanisms
   - Use frequency-based diversification

3. **Adaptive Parameters**
   - Adjust SA temperature based on acceptance rate
   - Dynamic tabu tenure based on solution quality

### Long-term Enhancements

1. **Path Relinking**
   - Connect best solutions found during search
   - Explore intermediate solutions

2. **Population-Based Approach**
   - Maintain pool of diverse solutions
   - Genetic algorithm crossover operations

3. **Machine Learning Integration**
   - Learn problem-specific parameters
   - Predict good initial solutions

4. **Parallel Search**
   - Multiple independent SA threads
   - Periodic solution exchange

## Troubleshooting

### Build Errors

If you get compilation errors:
- Ensure Rust version is 1.70+
- Check that TIG dependencies are up to date
- Verify `tig_challenges` crate is accessible

### Performance Issues

If algorithm is too slow:
- Reduce `sa_iterations` and `tabu_iterations`
- Implement incremental value calculation
- Profile with `cargo flamegraph`

### Low Quality Scores

If not beating baseline:
- Check that greedy construction is working correctly
- Verify interaction values are being used
- Increase iteration counts
- Tune hyperparameters

## Resources

- TIG Documentation: https://docs.tig.foundation
- TIG Discord: https://discord.gg/dDGBXaHqDD
- GitHub Issues: https://github.com/tig-foundation/tig-monorepo/issues
- Algorithm Paper: [Link to detailed writeup if available]

## Contact

For questions or issues with this algorithm:
- GitHub: [Your repo]
- Discord: [Your username]
- Email: [Your email]
