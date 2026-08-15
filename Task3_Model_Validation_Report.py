from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
import pandas as pd
import os


# --------------------------------------------------
# 1. File paths
# --------------------------------------------------

PDF_FILE = "Task3_Model_Validation_Report.pdf"

MODEL_FILE = "output/model_comparison.csv"
CV_FILE = "output/cv_results.csv"

RMSE_GRAPH = "output/model_comparison_rmse.png"
R2_GRAPH = "output/model_comparison_r2.png"
OVERFIT_GRAPH = "output/overfitting_analysis.png"


# --------------------------------------------------
# 2. Read model comparison results
# --------------------------------------------------

results = pd.read_csv(MODEL_FILE)

cv_results = pd.read_csv(CV_FILE)


# --------------------------------------------------
# 3. Create PDF document
# --------------------------------------------------

doc = SimpleDocTemplate(
    PDF_FILE,
    pagesize=A4,
    rightMargin=45,
    leftMargin=45,
    topMargin=45,
    bottomMargin=45
)


# --------------------------------------------------
# 4. Styles
# --------------------------------------------------

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "TitleCustom",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=20,
    leading=24,
    spaceAfter=15
)

heading_style = ParagraphStyle(
    "HeadingCustom",
    parent=styles["Heading2"],
    fontSize=14,
    leading=18,
    spaceBefore=10,
    spaceAfter=8
)

body_style = ParagraphStyle(
    "BodyCustom",
    parent=styles["BodyText"],
    fontSize=10,
    leading=15,
    spaceAfter=8
)

small_style = ParagraphStyle(
    "SmallCustom",
    parent=styles["BodyText"],
    fontSize=8,
    leading=10
)


# --------------------------------------------------
# 5. Story
# --------------------------------------------------

story = []


# --------------------------------------------------
# TITLE
# --------------------------------------------------

story.append(
    Paragraph(
        "Artificial Intelligence & Machine Learning<br/>"
        "Task 3: Model Validation, Overfitting Control & Hyperparameter Tuning",
        title_style
    )
)

story.append(
    Paragraph(
        "<b>Project:</b> California Housing Price Prediction",
        body_style
    )
)

story.append(Spacer(1, 10))


# --------------------------------------------------
# 1. INTRODUCTION
# --------------------------------------------------

story.append(
    Paragraph(
        "1. Introduction",
        heading_style
    )
)

story.append(
    Paragraph(
        "The objective of this task was to improve the reliability and "
        "generalization ability of the California Housing Price Prediction "
        "system developed in the previous task. The work focused on detecting "
        "overfitting, applying cross-validation, tuning model hyperparameters, "
        "and selecting a final model based on both predictive performance and "
        "generalization.",
        body_style
    )
)

story.append(
    Paragraph(
        "Three main regression approaches were evaluated: Linear Regression, "
        "Ridge Regression, and Decision Tree Regression. The Decision Tree was "
        "then optimized using GridSearchCV.",
        body_style
    )
)


# --------------------------------------------------
# 2. DATASET AND PREPROCESSING
# --------------------------------------------------

story.append(
    Paragraph(
        "2. Dataset and Preprocessing",
        heading_style
    )
)

story.append(
    Paragraph(
        "The California Housing dataset was used for this task. The target "
        "variable was median house value, while the input variables included "
        "location, housing age, rooms, bedrooms, population, households, and "
        "median income related features.",
        body_style
    )
)

story.append(
    Paragraph(
        "The dataset was divided into training and testing sets using an "
        "80:20 split. Numerical features were standardized and categorical "
        "features were encoded using a preprocessing pipeline. Missing "
        "values were handled during preprocessing to ensure that the "
        "regression models could train successfully.",
        body_style
    )
)


# --------------------------------------------------
# 3. OVERFITTING ANALYSIS
# --------------------------------------------------

story.append(
    Paragraph(
        "3. Overfitting Analysis",
        heading_style
    )
)

story.append(
    Paragraph(
        "An unrestricted Decision Tree was first trained to identify "
        "overfitting. The model achieved a training RMSE of 0.00 and a "
        "training R² of 1.00. However, its testing RMSE was 69,175.77 and "
        "testing R² was 0.6348.",
        body_style
    )
)

story.append(
    Paragraph(
        "The large difference between training and testing performance "
        "indicated severe overfitting. The tree was able to memorize the "
        "training observations but did not generalize equally well to unseen "
        "data.",
        body_style
    )
)

if os.path.exists(OVERFIT_GRAPH):
    story.append(
        Image(
            OVERFIT_GRAPH,
            width=6.2 * inch,
            height=3.3 * inch
        )
    )

story.append(Spacer(1, 8))


# --------------------------------------------------
# 4. CROSS VALIDATION
# --------------------------------------------------

story.append(
    Paragraph(
        "4. Cross-Validation",
        heading_style
    )
)

story.append(
    Paragraph(
        "Five-fold cross-validation was used to obtain a more reliable "
        "estimate of Decision Tree performance. The training data was "
        "divided into five folds, with four folds used for training and "
        "one fold used for validation in each iteration.",
        body_style
    )
)

story.append(
    Paragraph(
        "The five-fold RMSE values were approximately 71,661.30, "
        "69,163.22, 69,553.22, 67,770.41, and 70,809.20. "
        "The average cross-validation RMSE was approximately 69,791.47.",
        body_style
    )
)

story.append(
    Paragraph(
        "Cross-validation reduces dependence on a single train-test split "
        "and provides a more stable estimate of model performance.",
        body_style
    )
)


# --------------------------------------------------
# 5. HYPERPARAMETER TUNING
# --------------------------------------------------

story.append(
    Paragraph(
        "5. Hyperparameter Tuning",
        heading_style
    )
)

story.append(
    Paragraph(
        "GridSearchCV was used to systematically tune the Decision Tree. "
        "The two main hyperparameters were max_depth and "
        "min_samples_split. These parameters control the complexity of "
        "the tree and help prevent excessive splitting and memorization.",
        body_style
    )
)

story.append(
    Paragraph(
        "<b>Best hyperparameters:</b><br/>"
        "max_depth = 10<br/>"
        "min_samples_split = 20<br/>"
        "Best cross-validation RMSE = 61,824.52",
        body_style
    )
)

story.append(
    Paragraph(
        "The grid search evaluated 16 hyperparameter combinations using "
        "five-fold cross-validation. The selected configuration provided "
        "better validation performance while controlling model complexity.",
        body_style
    )
)


# --------------------------------------------------
# 6. MODEL COMPARISON
# --------------------------------------------------

story.append(
    Paragraph(
        "6. Model Comparison",
        heading_style
    )
)

story.append(
    Paragraph(
        "The following table summarizes the performance of the evaluated "
        "models. Lower RMSE is better, while higher R² is better.",
        body_style
    )
)


# Table data
table_data = [
    [
        "Model",
        "Train RMSE",
        "Test RMSE",
        "Train R²",
        "Test R²"
    ]
]

for _, row in results.iterrows():
    table_data.append([
        str(row["Model"]),
        f'{row["Train RMSE"]:.2f}',
        f'{row["Test RMSE"]:.2f}',
        f'{row["Train R2"]:.4f}',
        f'{row["Test R2"]:.4f}'
    ])


table = Table(
    table_data,
    colWidths=[
        1.55 * inch,
        1.0 * inch,
        1.0 * inch,
        0.85 * inch,
        0.85 * inch
    ]
)

table.setStyle(
    TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
    ])
)

story.append(table)
story.append(Spacer(1, 10))


if os.path.exists(RMSE_GRAPH):
    story.append(
        Image(
            RMSE_GRAPH,
            width=6.2 * inch,
            height=3.3 * inch
        )
    )


# --------------------------------------------------
# 7. FINAL MODEL SELECTION
# --------------------------------------------------

story.append(
    Paragraph(
        "7. Final Model Selection and Justification",
        heading_style
    )
)

story.append(
    Paragraph(
        "The Tuned Decision Tree was selected as the final model because "
        "it achieved a test RMSE of 60,795.53 and a test R² of 0.7179. "
        "These results were better than the unrestricted Decision Tree, "
        "which had a test RMSE of 69,175.77 and test R² of 0.6348.",
        body_style
    )
)

story.append(
    Paragraph(
        "After tuning, the training RMSE increased from 0.00 to 50,424.76. "
        "Although this represents lower training accuracy, it is desirable "
        "because the original model was severely overfitted. The testing "
        "RMSE decreased by approximately 12.1%, showing improved "
        "generalization.",
        body_style
    )
)

story.append(
    Paragraph(
        "The tuned model produced a training R² of 0.8098 and testing R² "
        "of 0.7179. The difference between training and testing RMSE was "
        "approximately 10,370.76, which is substantially more reasonable "
        "than the unrestricted tree's very large generalization gap.",
        body_style
    )
)

story.append(
    Paragraph(
        "The best cross-validation RMSE of 61,824.52 was also reasonably "
        "close to the final test RMSE of 60,795.53. This provides additional "
        "evidence that the tuned model has stable generalization performance.",
        body_style
    ))


# --------------------------------------------------
# 8. CONCLUSION
# --------------------------------------------------

story.append(
    Paragraph(
        "8. Conclusion",
        heading_style
    )
)

story.append(
    Paragraph(
        "This task demonstrated the importance of model validation and "
        "hyperparameter tuning in machine learning. A model with excellent "
        "training performance is not necessarily reliable on unseen data. "
        "The unrestricted Decision Tree clearly demonstrated this problem.",
        body_style
    )
)

story.append(
    Paragraph(
        "Cross-validation provided a more reliable performance estimate, "
        "while GridSearchCV systematically identified hyperparameters that "
        "controlled the complexity of the Decision Tree. The resulting "
        "Tuned Decision Tree achieved better testing performance and a "
        "smaller generalization gap.",
        body_style
    )
)

story.append(
    Paragraph(
        "Therefore, the final workflow demonstrates a practical machine "
        "learning process: train baseline models, detect overfitting, "
        "validate performance using cross-validation, tune hyperparameters, "
        "and select a model based on both accuracy and generalization.",
        body_style
    )
)


# --------------------------------------------------
# 9. Build PDF
# --------------------------------------------------

doc.build(story)

print("PDF created successfully!")
print(f"Saved as: {PDF_FILE}")