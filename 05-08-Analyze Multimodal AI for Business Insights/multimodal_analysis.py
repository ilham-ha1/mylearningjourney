"""
Multimodal AI Model Analysis for Business Stakeholders
Course: Analyze Multimodal AI for Business Insights
Module 1: Multimodal Model Output Analysis and Stakeholder Communication

Learning Objective: Analyze multimodal model outputs to communicate insights to stakeholders
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix
import shap
import warnings
warnings.filterwarnings('ignore')

# Set random seed for reproducibility
np.random.seed(42)

# ============================================================================
# PROVIDED CODE - DO NOT MODIFY
# ============================================================================

def load_sample_data():
    """
    Load simulated multimodal customer feedback data
    Represents BMW Group customer sentiment analysis results
    """
    n_samples = 1000

    # Generate synthetic multimodal data
    data = {
        'customer_id': range(n_samples),
        'image_confidence': np.random.beta(2, 2, n_samples),
        'text_confidence': np.random.beta(1.5, 2, n_samples),
        'audio_confidence': np.random.beta(1.8, 1.5, n_samples),
        'image_sentiment': np.random.choice(['Positive', 'Neutral', 'Negative'], n_samples, p=[0.5, 0.3, 0.2]),
        'text_sentiment': np.random.choice(['Positive', 'Neutral', 'Negative'], n_samples, p=[0.4, 0.35, 0.25]),
        'audio_sentiment': np.random.choice(['Positive', 'Neutral', 'Negative'], n_samples, p=[0.45, 0.3, 0.25]),
        'final_prediction': np.random.choice(['Positive', 'Neutral', 'Negative'], n_samples, p=[0.43, 0.32, 0.25]),
        'true_label': np.random.choice(['Positive', 'Neutral', 'Negative'], n_samples, p=[0.42, 0.33, 0.25])
    }

    # Add some realistic feature correlations
    df = pd.DataFrame(data)

    # Make predictions more realistic based on confidences
    high_conf_mask = (df['image_confidence'] > 0.7) & (df['text_confidence'] > 0.7)
    df.loc[high_conf_mask, 'final_prediction'] = 'Positive'

    return df

def generate_shap_values(data):
    """
    Generate simulated SHAP values for model explainability
    In real implementation, these would come from actual model analysis
    """
    n_samples = len(data)
    n_features = 8  # image_pixels, text_tokens, audio_features, etc.

    # Generate realistic SHAP values
    shap_values = np.random.normal(0, 0.3, (n_samples, n_features))

    feature_names = [
        'image_brightness', 'image_color_saturation', 'text_sentiment_words',
        'text_length', 'audio_tone', 'audio_speech_rate',
        'cross_modal_alignment', 'temporal_consistency'
    ]

    return shap_values, feature_names

# Load the dataset
print("Loading multimodal customer feedback data...")
df = load_sample_data()
shap_values, feature_names = generate_shap_values(df)

print(f"Dataset loaded: {len(df)} customer feedback samples")
print(f"Modalities: Image, Text, Audio")
print(f"Business Context: BMW Group customer sentiment analysis")
print("\n" + "="*60 + "\n")

# ============================================================================
# ACTIVITY 1: MODEL OUTPUT ANALYSIS
# ============================================================================

print("ACTIVITY 1: Analyzing Multimodal Model Performance")
print("Business Context: Executive team needs modality contribution insights")

# Examine basic dataset structure
print("\nDataset Overview:")
print(df.head())
print(f"\nDataset Shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Calculate confidence score distributions
print("\nConfidence Score Analysis:")
confidence_cols = ['image_confidence', 'text_confidence', 'audio_confidence']

for col in confidence_cols:
    mean_conf = df[col].mean()
    std_conf = df[col].std()
    print(f"{col}: Mean = {mean_conf:.3f}, Std = {std_conf:.3f}")

### PRACTICE CHALLENGE 1 ###
# TASK: Implement SHAP analysis to identify the top 3 features driving customer sentiment predictions across all modalities.
# Create a function that:
# 1. Analyzes SHAP values to rank feature importance
# 2. Returns the top 3 most influential features
# 3. Provides business context for each key feature
# 4. Calculates the average impact magnitude for stakeholder reporting

# YOUR CODE HERE


# ============================================================================
# ACTIVITY 2: CROSS-MODAL RELATIONSHIP DISCOVERY
# ============================================================================

print("\nACTIVITY 2: Cross-Modal Relationship Analysis")
print("Business Context: Product team needs interaction pattern insights")

# Basic correlation analysis setup
modality_predictions = df[['image_sentiment', 'text_sentiment', 'audio_sentiment']]
print("\nSentiment Distribution by Modality:")
for col in modality_predictions.columns:
    print(f"\n{col}:")
    print(df[col].value_counts(normalize=True))

### PRACTICE CHALLENGE 2 ###
# TASK: Create a bias detection analysis that identifies potential fairness issues across different customer demographics or product categories.
# Implement a function that:
# 1. Simulates demographic/category splits in the data
# 2. Analyzes prediction patterns across different groups
# 3. Identifies systematic differences that could indicate bias
# 4. Generates specific recommendations for model improvement
# 5. Creates visualizations suitable for stakeholder review

# YOUR CODE HERE


# ============================================================================
# ACTIVITY 3: STAKEHOLDER COMMUNICATION FRAMEWORK
# ============================================================================

print("\nACTIVITY 3: Business Insight Generation")
print("Business Context: Executive presentation for strategic decision-making")

# Calculate overall model performance metrics
from sklearn.metrics import accuracy_score, classification_report

overall_accuracy = accuracy_score(df['true_label'], df['final_prediction'])
print(f"\nOverall Model Accuracy: {overall_accuracy:.3f}")

# Generate classification report
report = classification_report(df['true_label'], df['final_prediction'], output_dict=True)
print("\nDetailed Performance by Sentiment Class:")
for class_name, metrics in report.items():
    if isinstance(metrics, dict) and class_name != 'accuracy':
        precision = metrics.get('precision', 0)
        recall = metrics.get('recall', 0)
        f1 = metrics.get('f1-score', 0)
        print(f"{class_name}: Precision={precision:.3f}, Recall={recall:.3f}, F1={f1:.3f}")

### PRACTICE CHALLENGE 3 ###
# TASK: Design a monitoring framework that alerts business teams when model performance degrades in ways that impact customer satisfaction.
# Create a comprehensive monitoring system that:
# 1. Defines key performance indicators (KPIs) that matter to business stakeholders
# 2. Sets threshold alerts for different types of performance degradation
# 3. Creates an escalation protocol for different severity levels
# 4. Generates automated business-friendly alert messages
# 5. Includes both technical metrics and customer satisfaction proxies

# YOUR CODE HERE


# ============================================================================
# SUMMARY SECTION
# ============================================================================

print("\n" + "="*60)
print("LAB SUMMARY")
print("="*60)
print("Key Business Insights to Communicate:")
print("1. [Your SHAP analysis insights here]")
print("2. [Your cross-modal relationship findings here]")
print("3. [Your bias detection recommendations here]")
print("4. [Your monitoring framework design here]")
print("\nExecutive Summary:")
print("- Model performance suitable for production deployment: [Yes/No + reasoning]")
print("- Primary business risks identified: [List key risks]")
print("- Recommended next steps: [Specific actionable items]")
print("="*60)

