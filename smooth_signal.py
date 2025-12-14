import pandas as pd
import matplotlib.pyplot as plt

# File names
file_raw = "c:/Users/mmozu/OneDrive/Desktop/signal_plot.csv"      # Assuming this is your original noisy data (N=1)
file_averaged = "c:/Users/mmozu/OneDrive/Desktop/plot_signal_2.csv" # Your new smoother data (N=10 or N=50)

# --- Load Data Safely ---
try:
    # Load Raw Data (N=1)
    df_raw = pd.read_csv(file_raw, header=None, names=['Time (s)', 'Raw Reading'])
    
    # Load Averaged Data (N > 1)
    df_avg = pd.read_csv(file_averaged, header=None, names=['Time (s)', 'Averaged Reading'])
    
    print("Successfully loaded both raw and averaged datasets.")

except FileNotFoundError as e:
    print(f"Error: One or both files were not found: {e}")
    print("Please ensure both 'signal_plot.csv' (Raw) and 'plot_signal_2.csv' (Averaged) are in the correct directory.")
    exit()

# --- Plotting Comparison ---
plt.figure(figsize=(12, 7))
plt.suptitle('Effect of Signal Averaging on Noise Reduction', fontsize=16, fontweight='bold')

# 1. Plot the Raw Data (Noisy)
# Use a very thin line to show the noise obscuring the signal
plt.plot(df_raw['Time (s)'], df_raw['Raw Reading'], 
         label='Raw Data (N=1)', linewidth=0.5, color='C0', alpha=0.6)

# 2. Plot the Averaged Data (Smoothed)
# Use a thicker line for the averaged signal to make it stand out
# NOTE: Update the label with the window size you used (e.g., N=10 or N=50)
plt.plot(df_avg['Time (s)'], df_avg['Averaged Reading'], 
         label='Averaged Data (N=10)', linewidth=2.0, color='C3')

plt.xlabel('Time (s)')
plt.ylabel('Brightness (AU)')
plt.grid(True, linestyle=':', alpha=0.7)
plt.legend()
plt.tight_layout(rect=[0, 0, 1, 0.96]) # Adjust for suptitle

# Save the plot
plot_filename = "comparison_plot.png"
plt.savefig(plot_filename)
print(f"Plot saved successfully as {plot_filename}")

# Display the interactive window
plt.show()