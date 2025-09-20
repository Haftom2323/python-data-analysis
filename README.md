# Iris Dataset Analysis

This project performs an exploratory data analysis (EDA) on the famous Iris flower dataset, which contains measurements of various iris flowers and their species. The analysis includes data exploration, statistical analysis, and visualization.

## Dataset

The Iris dataset contains measurements for 150 iris flowers from three different species:
- Setosa
- Versicolor
- Virginica

For each flower, the following measurements are recorded:
- Sepal length (cm)
- Sepal width (cm)
- Petal length (cm)
- Petal width (cm)
- Species

## Requirements

To run this project, you'll need Python 3.7+ and the following Python packages:
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/yourusername/iris-analysis.git
   cd iris-analysis
   ```

2. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the analysis script:
```bash
python data_analysis.py
```

This will:
1. Load and explore the Iris dataset
2. Perform basic statistical analysis
3. Generate visualizations in the `plots` directory

## Output

The script generates the following visualizations:
1. `line_plot_petal_length.png` - Trend of petal length by species
2. `bar_plot_sepal_length.png` - Average sepal length comparison by species
3. `histogram_petal_width.png` - Distribution of petal width
4. `scatter_plot_sepal_vs_petal.png` - Relationship between sepal and petal length
5. `pairplot_all_features.png` - Pairplot showing relationships between all features

## Analysis Summary

The analysis reveals:
- Clear distinctions in measurements between different iris species
- Strong correlations between petal measurements
- Setosa flowers are generally smaller than Versicolor and Virginica
- Virginica has the largest flowers on average

## Contributing

Feel free to submit issues and enhancement requests.

## License

This project is open source and available under the [MIT License](LICENSE).
