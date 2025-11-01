# Selection Sort: Comprehensive Implementation and Analysis

This repository provides an in-depth exploration of the Selection Sort algorithm, featuring multiple implementations, theoretical analysis, and performance benchmarking tools.

## 📚 Repository Contents

- **`COMPREHENSIVE_ANALYSIS.md`** - Detailed theoretical analysis covering algorithmic foundations, complexity analysis, variants, and practical applications
- **`selection_sort.py`** - Complete Python implementation with multiple variants and analysis tools
- **`README.md`** - This overview document

## 🔍 Algorithm Overview

Selection Sort is a comparison-based sorting algorithm that operates by repeatedly finding the minimum element from the unsorted portion and placing it at the beginning. Despite its O(n²) time complexity, it serves as an excellent educational tool for understanding fundamental sorting concepts.

### Key Characteristics
- **Time Complexity**: Θ(n²) in all cases (best, average, worst)
- **Space Complexity**: O(1) - in-place sorting
- **Stability**: Unstable
- **Adaptive**: No - performance doesn't improve on partially sorted data

## 🚀 Quick Start

```python
from selection_sort import selection_sort_basic

# Basic usage
arr = [64, 34, 25, 12, 22, 11, 90]
selection_sort_basic(arr)
print(arr)  # [11, 12, 22, 25, 34, 64, 90]
```

## 📊 Implementation Variants

### 1. Basic Selection Sort
Standard implementation with clear, educational code structure.

### 2. Bidirectional Selection Sort
Optimized variant that finds both minimum and maximum in each pass, reducing iterations by ~50%.

### 3. Recursive Selection Sort
Demonstrates the recursive nature of the selection process.

### 4. Generic Selection Sort
Supports custom comparison functions and reverse sorting.

### 5. Statistical Selection Sort
Tracks detailed operation statistics (comparisons, swaps, iterations).

## 🔬 Analysis Tools

The repository includes comprehensive analysis tools:

- **Performance Benchmarking**: Compare different variants
- **Complexity Verification**: Empirical validation of O(n²) behavior
- **Case Analysis**: Performance on best/worst/average case inputs
- **Statistical Tracking**: Detailed operation counting

## 📈 Usage Examples

### Performance Analysis
```python
from selection_sort import SelectionSortAnalyzer

analyzer = SelectionSortAnalyzer()

# Benchmark different variants
results = analyzer.benchmark_variants([100, 200, 400, 800])

# Verify complexity empirically
complexity_data = analyzer.verify_complexity(max_size=1000)

# Analyze different input cases
case_results = analyzer.analyze_best_worst_cases(size=500)
```

### Custom Sorting
```python
from selection_sort import selection_sort_generic

# Sort by string length
words = ["python", "java", "c", "javascript", "go"]
selection_sort_generic(words, key=len)

# Sort in descending order
numbers = [3, 1, 4, 1, 5, 9, 2, 6]
selection_sort_generic(numbers, reverse=True)
```

## 🎓 Educational Value

This implementation is designed for:
- **Algorithm Education**: Clear, well-commented code for learning
- **Complexity Analysis**: Empirical verification of theoretical bounds
- **Comparative Studies**: Multiple variants for performance comparison
- **Research**: Statistical tools for detailed algorithm analysis

## 📖 Theoretical Background

For comprehensive theoretical analysis including:
- Mathematical complexity derivation
- Algorithmic invariants and correctness proofs
- Information-theoretic perspective
- Comparative analysis with other sorting algorithms
- Advanced variants and optimizations

Please refer to `COMPREHENSIVE_ANALYSIS.md`.

## 🔧 Requirements

- Python 3.6+
- No external dependencies for core functionality
- Optional: matplotlib for visualization (if extending the analysis)

## 🤝 Contributing

This repository serves as an educational resource. Contributions that enhance the educational value, add new variants, or improve the analysis tools are welcome.

## 📄 License

This project is open source and available under standard educational use terms.

---

*This implementation prioritizes educational clarity and comprehensive analysis over production optimization.*