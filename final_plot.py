import pandas as pd
import matplotlib.pyplot as plt

# --- 1. File Names and Parameters ---
file_raw = "c:/Users/mmozu/OneDrive/Desktop/invisible_raw.csv"      
file_averaged = "c:/Users/mmozu/OneDrive/Desktop/recovered_avg.csv" 
# CRITICAL: Adjust this N value to what you used in the Arduino for recovery (50 or 100)
N_value = 50 

# --- 2. Load Data Safely ---
try:
    # Load the Raw (Invisible) Data
    df_raw = pd.read_csv(file_raw, header=None, names=['Time (s)', 'Raw Reading'])
    
    # Load the Averaged (Recovered) Data
    df_avg = pd.read_csv(file_averaged, header=None, names=['Time (s)', 'Averaged Reading'])
    
    print("Successfully loaded invisible raw and recovered averaged datasets.")

except FileNotFoundError as e:
    print(f"Error: One or both files were not found: {e}")
    print("Please check your file names: 'invisible_raw.csv' and 'recovered_avg.csv'.")
    exit()

# ... (After data loading and time reset code) ...

# 1. --- Filter Data for Zoom ---
# The period was 2.0 seconds. Let's look at the first 4 seconds (two periods).
ZOOM_TIME_LIMIT = 4.0 
# Create a new DataFrame containing only the zoomed-in data from the *averaged* signal
df_zoom = df_avg[df_avg['Time (s)'] <= ZOOM_TIME_LIMIT]
# You can also adjust the time limit if 4.0 seconds doesn't look right.


# ... (Previous code for loading data, time reset, and creating df_zoom) ...

# --- ADC Resolution Plot (using plt.step) ---
plt.figure(figsize=(12, 7))
plt.suptitle(f'Analog-to-Digital Converter (N={N_value} Averaging)', 
             fontsize=16, fontweight='bold')

# 🌟 CRITICAL CHANGE: Use plt.step() 🌟
# 'where='post' ensures the step line extends horizontally AFTER the point.
plt.step(df_zoom['Time (s)'], df_zoom['Averaged Reading'], 
         label=f'Small Amplitude Signal', 
         where='post', 
         linewidth=3.0, # Use a thick line to highlight the steps
         color='C3')

# Optional: Add small markers at the actual data points for clarity
plt.plot(df_zoom['Time (s)'], df_zoom['Averaged Reading'], 
         linestyle='', # Do not draw lines
         marker='o', 
         markersize=3, 
         color='C3')


plt.xlabel('Time (s)')
plt.ylabel('Brightness (AU)')

# The ADC quantization steps should be visually apparent on the y-axis
plt.grid(True, linestyle=':', alpha=0.7) 
plt.legend(loc='upper right')
plt.tight_layout(rect=[0, 0, 1, 0.96]) 

# Save and Show
plot_filename = "final_ADC_step_plot.png"
plt.savefig(plot_filename)
plt.show() 
print(f"Plot saved successfully as {plot_filename}")