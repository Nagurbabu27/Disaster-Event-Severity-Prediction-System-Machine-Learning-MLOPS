# Model Comparison

| Model | Size MB | Train time s | Predict ms | Train acc % | Val acc % | Gap % | Eligible | Status |
|---|---|---|---|---|---|---|---|---|
| KNN | 1.2776 | 0.0287 | 2.3912 | 100.0 | 99.99 | 0.01 | Yes | finalist_runner_up |
| Decision Tree | 0.0026 | 0.0116 | 0.7507 | 100.0 | 99.99 | 0.01 | Yes | champion |
| SVM | 0.1044 | 0.9479 | 1.6946 | 99.97 | 99.97 | -0.0 | Yes | finalist_runner_up |
| Gaussian NB | 0.0019 | 0.0121 | 1.622 | 95.05 | 95.03 | 0.02 | Yes | eligible_but_below_accuracy_tolerance |
| Random Forest | 0.1884 | 0.6119 | 75.7378 | 99.97 | 99.97 | -0.0 | Yes | finalist_runner_up |
| Gradient Boosting | 0.2467 | 1.3449 | 2.0246 | 100.0 | 99.99 | 0.01 | Yes | finalist_runner_up |

**Champion:** Decision Tree
