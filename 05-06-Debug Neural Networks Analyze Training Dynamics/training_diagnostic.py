import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def load_training_data():
    """Load training logs for analysis"""
    # PROVIDED CODE - DO NOT MODIFY
    epochs = np.arange(1, 201)
    np.random.seed(42)

    # Simulate training curves with overfitting pattern
    train_loss = 2.5 * np.exp(-epochs/50) + 0.1 * np.random.normal(0, 0.1, 200)
    val_loss = 2.5 * np.exp(-epochs/60) + 0.3 * np.maximum(0, epochs-120)/50 + 0.15 * np.random.normal(0, 0.1, 200)

    # Simulate gradient norms with some instability
    grad_norms = 1.0 + 0.5 * np.random.normal(0, 0.2, 200)
    grad_norms[150:160] = grad_norms[150:160] * 5  # Simulate gradient spike

    return epochs, train_loss, val_loss, grad_norms

def analyze_loss_curves(epochs, train_loss, val_loss):
    """Analyze training and validation loss patterns"""
    # Create a figure for plotting
    plt.figure(figsize=(10, 6))

    ### PRACTICE CHALLENGE 1 ###
    # TASK: Plot training and validation loss curves on the same graph.
    # Identify and mark any epoch where overfitting begins (validation loss
    # starts increasing while training loss continues decreasing).
    # Print a message indicating whether overfitting is detected and at which epoch.
    # YOUR CODE HERE

    # SOLUTION CODE #
    plt.plot(epochs, train_loss, label='Training Loss', color='blue')
    plt.plot(epochs, val_loss, label='Validation Loss', color='red')
    plt.xlabel('Epochs')
    plt.ylabel('Loss')
    plt.title('Training vs Validation Loss')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Find overfitting onset
    divergence = val_loss - train_loss
    overfitting_start = np.where(divergence > 0.1)[0]
    if len(overfitting_start) > 0:
        onset_epoch = epochs[overfitting_start[0]]
        plt.axvline(x=onset_epoch, color='orange', linestyle='--',
                   label=f'Overfitting Onset (Epoch {onset_epoch})')
        plt.legend()
        print(f"Overfitting detected starting around epoch {onset_epoch}")
        plt.show()
        return onset_epoch
    else:
        print("No clear overfitting pattern detected")
        plt.show()
        return None
    # END SOLUTION CODE #


def analyze_gradient_norms(epochs, grad_norms):
    """Analyze gradient norm patterns for stability issues"""
    # Create a figure for plotting
    plt.figure(figsize=(10, 6))

    ### PRACTICE CHALLENGE 2 ###
    # TASK: Plot gradient norms over time. Add a moving average to show trends.
    # Identify any spikes above a reasonable threshold (suggest 3.0).
    # Mark concerning spikes on the plot and print recommendations for gradient clipping.
    # YOUR CODE HERE

    # SOLUTION CODE #
    plt.plot(epochs, grad_norms, alpha=0.7, label='Gradient Norms')

    # Add moving average for trend
    window = 10
    grad_smooth = pd.Series(grad_norms).rolling(window).mean()
    plt.plot(epochs, grad_smooth, color='red', linewidth=2,
             label=f'{window}-Epoch Moving Average')

    # Flag concerning spikes
    threshold = 3.0
    spikes = grad_norms > threshold
    if np.any(spikes):
        spike_epochs = epochs[spikes]
        plt.scatter(spike_epochs, grad_norms[spikes],
                   color='red', s=50, zorder=5, label='Concerning Spikes')
        print(f"Gradient spikes detected at epochs: {spike_epochs}")
        print(f"Recommend gradient clipping at threshold: {threshold}")

    plt.xlabel('Epochs')
    plt.ylabel('Gradient L2 Norm')
    plt.title('Gradient Norm Analysis')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.show()

    return np.any(spikes)
    # END SOLUTION CODE #


def generate_diagnostic_report(overfitting_epoch, gradient_issues):
    """Generate comprehensive diagnostic report"""
    ### PRACTICE CHALLENGE 3 ###
    # TASK: Create a formatted diagnostic report that summarizes:
    # 1. Whether overfitting was detected (and at which epoch)
    # 2. Whether gradient instability was found
    # 3. Specific recommendations for the next training run
    # Make it professional and actionable for ML engineers.
    # YOUR CODE HERE

    # SOLUTION CODE #
    print("\n" + "="*50)
    print("TRAINING DIAGNOSTICS REPORT")
    print("="*50)

    if overfitting_epoch:
        print(f"⚠️  OVERFITTING detected starting at epoch {overfitting_epoch}")
        print("   Recommendation: Implement early stopping or increase regularization")
    else:
        print("✅ No overfitting detected - model generalizing well")

    if gradient_issues:
        print("⚠️  GRADIENT INSTABILITY detected")
        print("   Recommendation: Implement gradient clipping with max norm 2.0")
    else:
        print("✅ Gradient norms stable throughout training")

    print("\nNext steps: Review hyperparameters and implement recommended interventions")
    # END SOLUTION CODE #


# Main execution - PROVIDED CODE - DO NOT MODIFY
if __name__ == "__main__":
    print("Loading training data...")
    epochs, train_loss, val_loss, grad_norms = load_training_data()

    print("Analyzing loss curves...")
    overfitting_epoch = analyze_loss_curves(epochs, train_loss, val_loss)

    print("Analyzing gradient norms...")
    gradient_issues = analyze_gradient_norms(epochs, grad_norms)

    print("Generating diagnostic report...")
    generate_diagnostic_report(overfitting_epoch, gradient_issues)

    print("Analysis complete!")
