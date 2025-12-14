import pandas as pd
import matplotlib.pyplot as plt

# The file name you provided
file_name = "c:/Users/mmozu/OneDrive/Desktop/signal_plot.csv"

# --- Data Loading ---
try:
    # Load the CSV. We assume two columns with no headers: Time and Sensor Reading (Analog Value).
    df = pd.read_csv(file_name, header=None, names=['Time (s)', 'Sensor Reading'])
    
    print(f"Successfully loaded {file_name}. Plotting data...")

except FileNotFoundError:
    print(f"Error: The file '{file_name}' was not found.")
    print("Please ensure the file is in the same directory as this script.")
    exit()
except pd.errors.ParserError:
    print(f"Error: Could not parse '{file_name}'.")
    print("Ensure the data is comma-separated with two columns (Time, Reading).")
    exit()


# --- Plotting the Noisy Signal ---
plt.figure(figsize=(10, 6))

# Use a thin line (linewidth=0.5) to emphasize the noise and high sampling rate
plt.plot(df['Time (s)'], df['Sensor Reading'], label='Raw Sensor Data', linewidth=0.5, color='C3')

plt.title('Raw (Noisy) Measurement of Sinusoidal Light Signal')
plt.xlabel('Time (s)')
plt.ylabel('Brightness (AU)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()

# 1. Save the plot to an image file (for your lab report)
plot_filename = "noisy_signal_plot.png"
plt.savefig(plot_filename)
print(f"Plot saved successfully as {plot_filename}")

# 2. Add this line to display the interactive plot window!
# NOTE: This line MUST be the last plotting command.
plt.show() 

print("Interactive plot window opened. Use the tools at the bottom to zoom.")