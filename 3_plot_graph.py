import pandas as pd
import matplotlib.pyplot as plt

# --- 1. File Names (ADJUST THESE IF NECESSARY) ---
file_N1 = "c:/Users/mmozu/OneDrive/Desktop/signal_plot.csv"      # Raw Data (N=1)
file_N5 = "c:/Users/mmozu/OneDrive/Desktop/N_5_data.csv"    # Light Averaging (N=5)
file_N10 = "c:/Users/mmozu/OneDrive/Desktop/plot_signal_2.csv"    # Medium Averaging (N=10)

# --- 2. Load Data Safely ---
try:
    df_N1 = pd.read_csv(file_N1, header=None, names=['Time (s)', 'Reading_N1'])
    df_N5 = pd.read_csv(file_N5, header=None, names=['Time (s)', 'Reading_N5'])
    df_N10 = pd.read_csv(file_N10, header=None, names=['Time (s)', 'Reading_N10'])
    
    print("Successfully loaded datasets for N=1, N=5, and N=10.")

except FileNotFoundError as e:
    print(f"Error: One or more files were not found: {e}")
    print("Please check and correct your file names or paths.")
    exit()

# --- 3. Multi-Line Comparison Plot ---
plt.figure(figsize=(12, 7))
plt.suptitle('Noise Reduction with Increasing Averaging Window (N)', 
             fontsize=16, fontweight='bold')

# Plot N=1 (Raw/Noisy) - Thinnest line, low alpha
plt.plot(df_N1['Time (s)'], df_N1['Reading_N1'], 
         label='N=1 (Raw Data, Max Noise)', linewidth=0.5, color='C0', alpha=0.5)

# Plot N=5 (Light Smoothing) - Thicker line
plt.plot(df_N5['Time (s)'], df_N5['Reading_N5'], 
         label='N=5 (Light Averaging)', linewidth=1.5, color='C2')

# Plot N=10 (Medium Smoothing) - Thickest line, clearest signal
plt.plot(df_N10['Time (s)'], df_N10['Reading_N10'], 
         label='N=10 (Medium Averaging)', linewidth=2.5, color='C3')

plt.xlabel('Time (s)')
plt.ylabel('Brightness (AU)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend(loc='lower right')
plt.tight_layout(rect=[0, 0, 1, 0.96]) # Adjust layout for the main title

# Save the plot
plot_filename = "N1_5_10_comparison_plot.png"
plt.savefig(plot_filename)
print(f"Plot saved successfully as {plot_filename}")

# Display the interactive window
plt.show()