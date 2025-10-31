from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem, Table, TableStyle
from reportlab.lib import colors

# Define PDF file path
pdf_path = "/mnt/data/AI_Development_Workflow_Assignment.pdf"

# Create the document
doc = SimpleDocTemplate(pdf_path, pagesize=A4, title="Understanding the AI Development Workflow")
styles = getSampleStyleSheet()
styleN = styles["Normal"]
styleH = styles["Heading1"]
styleH2 = styles["Heading2"]
styleH3 = styles["Heading3"]

# Custom paragraph style
styleBody = ParagraphStyle('body', fontSize=11, leading=14)

# Content
content = []

content.append(Paragraph("Understanding the AI Development Workflow", styleH))
content.append(Paragraph("Course: AI for Software Engineering", styleBody))
content.append(Paragraph("Duration: 7 Days", styleBody))
content.append(Paragraph("Total Points: 100", styleBody))
content.append(Spacer(1, 12))

# --- Part 1 ---
content.append(Paragraph("Part 1: Short Answer Questions (30 Points)", styleH2))

content.append(Paragraph("1. Problem Definition (6 points)", styleH3))
content.append(Paragraph("<b>Problem:</b> Predicting student dropout rates in a university.", styleBody))
content.append(Paragraph("<b>Objectives:</b>", styleBody))
objectives = ["Identify students at risk of dropping out early in the semester.",
               "Support intervention programs through predictive alerts.",
               "Improve overall student retention rates by 15% in one academic year."]
content.append(ListFlowable([ListItem(Paragraph(o, styleBody)) for o in objectives], bulletType='1'))
content.append(Paragraph("<b>Stakeholders:</b> University Administration, Academic Advisors.", styleBody))
content.append(Paragraph("<b>Key Performance Indicator (KPI):</b> Model accuracy or AUC score.", styleBody))
content.append(Spacer(1, 12))

content.append(Paragraph("2. Data Collection & Preprocessing (8 points)", styleH3))
content.append(Paragraph("<b>Data Sources:</b>", styleBody))
sources = ["Student academic records (grades, attendance, course load).",
           "Demographic data and socioeconomic background."]
content.append(ListFlowable([ListItem(Paragraph(s, styleBody)) for s in sources], bulletType='1'))
content.append(Paragraph("<b>Potential Bias:</b> Socioeconomic bias — lower-income students may be unfairly labeled high-risk.", styleBody))
content.append(Paragraph("<b>Preprocessing Steps:</b>", styleBody))
steps = ["Handle missing values.", "Normalize numerical features.", "Encode categorical variables."]
content.append(ListFlowable([ListItem(Paragraph(s, styleBody)) for s in steps], bulletType='1'))
content.append(Spacer(1, 12))

content.append(Paragraph("3. Model Development (8 points)", styleH3))
content.append(Paragraph("<b>Model:</b> Random Forest Classifier", styleBody))
content.append(Paragraph("<b>Justification:</b> Handles non-linear relationships well and reduces overfitting.", styleBody))
content.append(Paragraph("<b>Data Split:</b> 70% Training, 15% Validation, 15% Test.", styleBody))
content.append(Paragraph("<b>Hyperparameters to Tune:</b>", styleBody))
hparams = ["Number of Trees (n_estimators)", "Maximum Depth (max_depth)"]
content.append(ListFlowable([ListItem(Paragraph(h, styleBody)) for h in hparams], bulletType='1'))
content.append(Spacer(1, 12))

content.append(Paragraph("4. Evaluation & Deployment (8 points)", styleH3))
content.append(Paragraph("<b>Metrics:</b> Precision and Recall.", styleBody))
content.append(Paragraph("<b>Concept Drift:</b> Change in data patterns over time; retrain quarterly.", styleBody))
content.append(Paragraph("<b>Challenge:</b> Scalability when handling large datasets.", styleBody))
content.append(Spacer(1, 12))

# --- Part 2 ---
content.append(Paragraph("Part 2: Case Study Application (40 Points)", styleH2))
content.append(Paragraph("<b>Scenario:</b> Predicting hospital readmission risk within 30 days.", styleBody))

content.append(Paragraph("Problem Scope", styleH3))
content.append(Paragraph("<b>Objectives:</b> Reduce readmissions, improve follow-up, optimize resources.", styleBody))
content.append(Paragraph("<b>Stakeholders:</b> Hospital Management, Medical Practitioners, Patients.", styleBody))

content.append(Paragraph("Data Strategy", styleH3))
content.append(Paragraph("<b>Data Sources:</b> EHRs, patient demographics, medical history.", styleBody))
content.append(Paragraph("<b>Ethical Concerns:</b> Privacy and bias in predictions.", styleBody))
content.append(Paragraph("<b>Preprocessing Pipeline:</b> Anonymization, handling missing data, feature engineering, scaling, encoding.", styleBody))

content.append(Paragraph("Model Development", styleH3))
content.append(Paragraph("<b>Model:</b> Logistic Regression (interpretable binary classifier).", styleBody))
content.append(Paragraph("<b>Confusion Matrix (Hypothetical):</b>", styleBody))

# Table for confusion matrix
data = [["", "Predicted Yes", "Predicted No"],
        ["Actual Yes", "80", "20"],
        ["Actual No", "10", "90"]]
table = Table(data, hAlign='LEFT')
table.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), colors.lightgrey),
                           ('BOX', (0, 0), (-1, -1), 1, colors.black),
                           ('GRID', (0, 0), (-1, -1), 0.5, colors.grey)]))
content.append(table)
content.append(Paragraph("<b>Precision:</b> 0.89, <b>Recall:</b> 0.80", styleBody))

content.append(Paragraph("Deployment", styleH3))
content.append(Paragraph("<b>Steps:</b> Deploy as API integrated with EHR, display risk scores, enable real-time updates.", styleBody))
content.append(Paragraph("<b>Compliance:</b> Ensure HIPAA and GDPR adherence.", styleBody))

content.append(Paragraph("Optimization", styleH3))
content.append(Paragraph("<b>Overfitting Mitigation:</b> Use L2 regularization and cross-validation.", styleBody))

# --- Part 3 ---
content.append(Paragraph("Part 3: Critical Thinking (20 Points)", styleH2))
content.append(Paragraph("<b>Ethics & Bias:</b> Biased data may lead to unfair predictions; mitigate with fairness-aware algorithms.", styleBody))
content.append(Paragraph("<b>Trade-offs:</b> Balance interpretability vs. accuracy; use lightweight models for low resources.", styleBody))

# --- Part 4 ---
content.append(Paragraph("Part 4: Reflection & Workflow Diagram (10 Points)", styleH2))
content.append(Paragraph("<b>Reflection:</b> Managing ethics and privacy was most challenging. With more time, expand datasets and use explainable AI tools.", styleBody))

content.append(Paragraph("<b>Workflow Diagram (CRISP-DM Inspired):</b>", styleBody))
content.append(Paragraph("Problem Definition → Data Collection → Preprocessing → Model Development → Evaluation → Deployment & Monitoring", styleBody))

# --- References ---
content.append(Spacer(1, 12))
content.append(Paragraph("<b>References</b>", styleH3))
refs = [
    "Han, J., Kamber, M., & Pei, J. (2011). Data Mining: Concepts and Techniques.",
    "IBM CRISP-DM Framework (2023). Cross Industry Standard Process for Data Mining.",
    "TensorFlow Documentation – Model Deployment with TensorFlow Serving."
]
content.append(ListFlowable([ListItem(Paragraph(r, styleBody)) for r in refs], bulletType='1'))

# Build the PDF
doc.build(content)

pdf_path
