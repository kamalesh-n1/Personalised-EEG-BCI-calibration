with open(r'scripts/generate_all_9_figures.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Box 4 in Fig 1
text = text.replace(
    '"Nested 5-fold inner CV for hyperparameters",',
    '"Nested inner CV for Ridge/SVR; RF fixed",\n    "Inner validation for GCN early stopping",'
)

# 2. Fig 2 Disattenuated callout
text = text.replace(
    'Disattenuated r_dis = 0.6277\\n"\n             f"Shared True Variance = 39.4%"',
    'Disattenuated r_dis = 0.6500\\n"\n             f"Shared True Variance = 42.3%"'
)

# 3. Fig 3 Box 1 & Box 2
text = text.replace(
    'ax.text(10, 63.5, "• Edge thresholding (top 15% wPLI) and graph Laplacians built on training pool", fontsize=8.4)',
    'ax.text(10, 63.5, "• Within-subject graph: top 15% wPLI built deterministically from own resting EEG", fontsize=8.4)'
)

text = text.replace(
    'ax.text(35, 44.5, "2. Nested 5-Fold Inner CV for Hyperparameters & Model Fitting",',
    'ax.text(35, 44.5, "2. Inner Hyperparameter Tuning and Model Fitting",'
)

text = text.replace(
    'ax.text(10, 39.5, "• Inner 5-fold cross-validation on 108 subjects to select Ridge α, SVR C/ε, tree parameters", fontsize=8.4)',
    'ax.text(10, 39.5, "• Inner 5-fold CV selects Ridge α and SVR C/ε; RF and ensemble weights fixed a priori", fontsize=8.4)'
)

with open(r'scripts/generate_all_9_figures.py', 'w', encoding='utf-8') as f:
    f.write(text)

print('generate_all_9_figures.py updated successfully!')
