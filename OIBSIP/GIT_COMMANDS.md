# Git Commands for OIBSIP Data Science Task 1 - Iris Flower Classification

## Initialization and First Commit

```bash
# 1. Initialize Git repository
git init

# 2. Add all files to the staging area
git add .

# 3. Commit the files with a descriptive message
git commit -m "Initial commit: Iris Flower Classification project"
```

## Creating the GitHub Repository

```bash
# 4. Create a new repository on GitHub named "OIBSIP" (all caps)
#    - Go to https://github.com/new
#    - Repository name: OIBSIP
#    - Description: Data Science - Iris Flower Classification Task 1
#    - Make it Public
#    - Do NOT initialize with README, .gitignore, or license (we already have these)
#    - Click "Create repository"
```

## Linking Local Repo to GitHub

```bash
# 5. Copy the remote repository URL from GitHub
#    It will look something like: https://github.com/username/OIBSIP.git

# 6. Add the remote origin
git remote add origin https://github.com/username/OIBSIP.git

# 7. Push the changes to GitHub (main branch)
git push -u origin main
```

## Alternative: Using master branch

```bash
# If your default branch is master instead of main:
git push -u origin master
```

## Folder Structure Verification

Ensure your repository contains the following files and folders:

```
OIBSIP/
├── iris_classification.ipynb     # Main Jupyter Notebook
├── README.md                      # Project readme
├── requirements.txt               # Python dependencies
├── iris_dataset.csv               # Exported dataset
└── screenshots/
    ├── pairplot.png               # Pairplot of features colored by species
    ├── boxplots.png               # Box plots for each feature by species
    ├── confusion_matrix_logistic_regression.png
    ├── confusion_matrix_k-nearest_neighbours.png
    ├── confusion_matrix_decision_tree.png
    ├── confusion_matrix_random_forest.png
    └── model_comparison.png       # Bar chart comparing model accuracy
```

## Quick Summary of Commands

```bash
git init
git add .
git commit -m "Initial commit"
# (Create GitHub repo OIBSIP, then)
git remote add origin https://github.com/username/OIBSIP.git
git push -u origin main
```

## Notes

- Replace `username` with your actual GitHub username
- The repository must be named exactly `OIBSIP` (all caps) as per the requirements
- All tasks for the OIBSIP Data Science internship go into this single repo
- Ensure `screenshots/` folder contains all generated plots before pushing