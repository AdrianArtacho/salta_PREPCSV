import pandas as pd

# Load the CSV file into a pandas DataFrame
input_file = 'INPUT/exp16a_light.csv'  # Replace with your file path
output_file = 'INPUT/exp16a_lightB.csv'  # Replace with your desired output file path

# Read the CSV file
df = pd.read_csv(input_file)

# Remove the 'brightest_spot_position' column if it exists
if 'brightest_spot_position' in df.columns:
    df.drop(columns=['brightest_spot_position'], inplace=True)
    print("'brightest_spot_position' column removed.")
else:
    print("'brightest_spot_position' column not found.")

# Save the modified DataFrame to a new CSV file
df.to_csv(output_file, index=False)
print(f"Modified CSV saved as {output_file}.")
