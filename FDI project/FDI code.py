import sys
import subprocess

def _install_and_import(package, import_name=None, fromlist=None):
    module_name = import_name or package
    try:
        return __import__(module_name, fromlist=fromlist or [])
    except ImportError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return __import__(module_name, fromlist=fromlist or [])

pd = _install_and_import("pandas")
sns = _install_and_import("seaborn")
plt = _install_and_import("matplotlib", "matplotlib.pyplot", fromlist=["pyplot"])

# 1. Load the data
df = pd.read_csv('FDI.csv')

# 2. Transform the data (Wider to Long format)
# This is a crucial step! Most analysis libraries prefer 'long' data.
df_melted = df.melt(id_vars=['DataSeries'], var_name='Year', value_name='Return')

# 3. Clean the data
# Convert strings to numbers and handle 'na' values automatically
df_melted['Return'] = pd.to_numeric(df_melted['Return'], errors='coerce')
df_melted['Year'] = pd.to_numeric(df_melted['Year'])

# 4. Filter for specific sectors to make the chart readable
selected_sectors = ['Total', 'Manufacturing', 'Finance & Insurance', 'Information & Communications']
df_subset = df_melted[df_melted['DataSeries'].isin(selected_sectors)]

# 5. Create the plot
plt.figure(figsize=(12, 6))
sns.lineplot(data=df_subset, x='Year', y='Return', hue='DataSeries', marker='o')

plt.title('Return on FDI in Singapore by Key Industries (1999-2024)')
plt.ylabel('Return (%)')
plt.xlabel('Year')
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig('fdi_trends.png')