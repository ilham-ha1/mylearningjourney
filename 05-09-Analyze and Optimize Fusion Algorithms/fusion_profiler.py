"""
Fusion Algorithm Profiler - Starter Code
Course: Analyze and Optimize Fusion Algorithms
Module 1: Algorithm Complexity Analysis and Profiling

PROVIDED CODE - DO NOT MODIFY
"""

import cProfile
import pstats
import time
import numpy as np
from memory_profiler import profile
import matplotlib.pyplot as plt

# PROVIDED CODE - DO NOT MODIFY
class MultimodalAttentionFusion:
    """
    Simplified multimodal fusion algorithm using attention mechanisms
    Combines vision, audio, and text features
    """

    def __init__(self, vision_dim=512, audio_dim=256, text_dim=768):
        self.vision_dim = vision_dim
        self.audio_dim = audio_dim
        self.text_dim = text_dim
        self.hidden_dim = 512

        # Initialize attention weights (normally learned parameters)
        np.random.seed(42)  # For reproducible results
        self.W_v = np.random.randn(vision_dim, self.hidden_dim) * 0.1
        self.W_a = np.random.randn(audio_dim, self.hidden_dim) * 0.1
        self.W_t = np.random.randn(text_dim, self.hidden_dim) * 0.1
        self.W_out = np.random.randn(self.hidden_dim * 3, self.hidden_dim) * 0.1

    def compute_attention(self, query, key, value):
        """Standard attention mechanism: Attention(Q,K,V) = softmax(QK^T/√d)V"""
        d_k = query.shape[-1]
        scores = np.dot(query, key.T) / np.sqrt(d_k)
        attention_weights = self.softmax(scores)
        attended_values = np.dot(attention_weights, value)
        return attended_values, attention_weights

    def softmax(self, x):
        """Numerically stable softmax implementation"""
        exp_x = np.exp(x - np.max(x, axis=-1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=-1, keepdims=True)

    def cross_modal_fusion(self, vision_features, audio_features, text_features):
        """
        Perform cross-modal attention fusion
        Each modality attends to others before final combination
        """
        # Project features to common space
        v_proj = np.dot(vision_features, self.W_v)
        a_proj = np.dot(audio_features, self.W_a)
        t_proj = np.dot(text_features, self.W_t)

        # Cross-modal attention computations
        v_attended, _ = self.compute_attention(v_proj, a_proj, t_proj)
        a_attended, _ = self.compute_attention(a_proj, t_proj, v_proj)
        t_attended, _ = self.compute_attention(t_proj, v_proj, a_proj)

        # Concatenate attended features
        fused_features = np.concatenate([v_attended, a_attended, t_attended], axis=-1)

        # Final projection
        output = np.dot(fused_features, self.W_out)
        return output

# PROVIDED CODE - DO NOT MODIFY
def generate_sample_data(seq_length=100):
    """Generate sample multimodal data for testing"""
    np.random.seed(123)
    vision_features = np.random.randn(seq_length, 512)
    audio_features = np.random.randn(seq_length, 256)
    text_features = np.random.randn(seq_length, 768)
    return vision_features, audio_features, text_features

# PROVIDED CODE - DO NOT MODIFY
def time_algorithm(fusion_model, vision, audio, text):
    """Time the fusion algorithm execution"""
    start_time = time.time()
    result = fusion_model.cross_modal_fusion(vision, audio, text)
    end_time = time.time()
    return end_time - start_time, result

### PRACTICE CHALLENGE 1 ###
# TASK: Implement cProfile analysis to capture detailed performance metrics of the fusion algorithm
# Use cProfile.run() to profile the cross_modal_fusion method
# Sort results by cumulative time to identify bottlenecks
# Print the top 10 most time-consuming functions

# YOUR CODE HERE


### PRACTICE CHALLENGE 2 ###
# TASK: Calculate and document the Big O time complexity for the main fusion operations
# Test with different sequence lengths (50, 100, 200, 400)
# Measure execution times and determine scaling behavior
# Document your complexity analysis with supporting evidence

# YOUR CODE HERE


### PRACTICE CHALLENGE 3 ###
# TASK: Propose a specific optimization strategy that could reduce memory usage by at least 30%
# Use memory_profiler to identify peak memory consumption
# Calculate theoretical space complexity
# Suggest concrete optimization techniques (sparse attention, checkpointing, etc.)
# Quantify expected memory reduction

# YOUR CODE HERE


if __name__ == "__main__":
    # Test the implementation
    print("Fusion Algorithm Profiler - Starting Analysis")

    # Initialize model and data
    fusion_model = MultimodalAttentionFusion()
    vision, audio, text = generate_sample_data(seq_length=100)

    print("Model initialized successfully")
    print(f"Vision features shape: {vision.shape}")
    print(f"Audio features shape: {audio.shape}")
    print(f"Text features shape: {text.shape}")

    # Your practice challenges will extend this basic setup
    print("\nReady for profiling analysis!")
