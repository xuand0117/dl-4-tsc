import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def classify_rank(school):
    """
    Classify school ranking based on school name.
    
    Args:
        school (str): School name
        
    Returns:
        str: Ranking category ('Top10', 'Top30', 'Top50', 'Others')
    """
    # Handle NaN and empty values
    if pd.isna(school) or school == '':
        return 'Others'
    
    # Convert to uppercase for case-insensitive matching
    school = str(school).upper()
    
    # Define ranking lists
    top10 = ['HARVARD', 'MIT', 'STANFORD']
    top30 = ['USC', 'NYU'] 
    top50 = ['BU', 'BOSTON UNIVERSITY', 'UIUC']
    
    # Classify based on school name matching
    if any(name in school for name in top10):
        return 'Top10'
    elif any(name in school for name in top30):
        return 'Top30'
    elif any(name in school for name in top50):
        return 'Top50'
    else:
        return 'Others'

# Sample data creation for demonstration
# Replace this section with your actual data loading
np.random.seed(42)
schools = [
    'Harvard University', 'MIT', 'Stanford University', 
    'USC', 'NYU', 'Boston University', 'UIUC', 
    'Other School 1', 'Other School 2'
]
data = {
    'School': np.random.choice(schools, 1000),
    'Admission_Success': np.random.choice([0, 1], 1000, p=[0.7, 0.3])
}
df_cleaned = pd.DataFrame(data)

# Apply school ranking classification
df_cleaned['School_Rank'] = df_cleaned['School'].astype(str).apply(classify_rank)

# Calculate funnel statistics
funnel_data = df_cleaned.groupby('School_Rank')['Admission_Success'].agg(['count', 'sum'])
funnel_data['Admission_Rate'] = funnel_data['sum'] / funnel_data['count']

# Print statistics for verification
print("School Ranking Distribution:")
print(funnel_data)
print(f"\nTotal Applications: {funnel_data['count'].sum()}")
print(f"Total Admissions: {funnel_data['sum'].sum()}")
print(f"Overall Admission Rate: {funnel_data['sum'].sum() / funnel_data['count'].sum():.2%}")

# Ensure proper ordering of ranking categories
rank_order = ['Top10', 'Top30', 'Top50', 'Others']
funnel_data = funnel_data.reindex(rank_order).dropna()

# Create the basic funnel chart
plt.figure(figsize=(12, 8))

# Create horizontal bar chart
y_pos = np.arange(len(funnel_data))
plt.barh(y_pos, funnel_data['count'], alpha=0.7, color='lightblue', 
         label='Total Applications', height=0.6)
plt.barh(y_pos, funnel_data['sum'], alpha=0.9, color='royalblue', 
         label='Admissions', height=0.6)

# Customize the plot
plt.yticks(y_pos, funnel_data.index)
plt.xlabel("Number of Students", fontsize=12)
plt.ylabel("School Ranking", fontsize=12)
plt.title("School Ranking Distribution: Applications vs Admissions (Funnel Chart)", 
          fontsize=14, pad=20)
plt.legend(loc='lower right', fontsize=11)

# Add percentage labels
for i, (idx, row) in enumerate(funnel_data.iterrows()):
    plt.text(row['count'] + 10, i, f"{row['Admission_Rate']:.1%}", 
             va='center', fontsize=10, weight='bold')

# Add grid for better readability
plt.grid(axis='x', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('funnel_chart_fixed.png', dpi=300, bbox_inches='tight')
print("\nBasic funnel chart saved as 'funnel_chart_fixed.png'")
plt.show()

# Create detailed analysis with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Left plot: Application vs Admission numbers
bars1 = ax1.barh(y_pos, funnel_data['count'], alpha=0.7, color='lightblue', 
                 label='Total Applications', height=0.6)
bars2 = ax1.barh(y_pos, funnel_data['sum'], alpha=0.9, color='royalblue', 
                 label='Admissions', height=0.6)

ax1.set_yticks(y_pos)
ax1.set_yticklabels(funnel_data.index)
ax1.set_xlabel("Number of Students", fontsize=12)
ax1.set_ylabel("School Ranking", fontsize=12)
ax1.set_title("Applications vs Admissions", fontsize=13, weight='bold')
ax1.legend(fontsize=10)
ax1.grid(axis='x', alpha=0.3, linestyle='--')

# Add value labels on bars
for i, (applications, admissions) in enumerate(zip(funnel_data['count'], funnel_data['sum'])):
    ax1.text(applications + 5, i, str(applications), va='center', fontsize=9)
    ax1.text(admissions + 5, i, str(admissions), va='center', fontsize=9, weight='bold')

# Right plot: Admission rates with color coding
admission_rates = funnel_data['Admission_Rate'] * 100
colors = ['red' if rate < 25 else 'orange' if rate < 35 else 'green' for rate in admission_rates]
bars = ax2.barh(y_pos, admission_rates, color=colors, alpha=0.8, height=0.6)

ax2.set_yticks(y_pos)
ax2.set_yticklabels(funnel_data.index)
ax2.set_xlabel("Admission Rate (%)", fontsize=12)
ax2.set_ylabel("School Ranking", fontsize=12)
ax2.set_title("Admission Rates by Ranking", fontsize=13, weight='bold')
ax2.grid(axis='x', alpha=0.3, linestyle='--')

# Add percentage labels on bars
for i, (rate, bar) in enumerate(zip(admission_rates, bars)):
    ax2.text(rate + 0.5, i, f"{rate:.1f}%", va='center', fontsize=10, weight='bold')

# Add legend for color coding
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor='red', alpha=0.8, label='< 25% (Highly Selective)'),
    Patch(facecolor='orange', alpha=0.8, label='25-35% (Selective)'),
    Patch(facecolor='green', alpha=0.8, label='> 35% (Moderate)')
]
ax2.legend(handles=legend_elements, loc='lower right', fontsize=9)

plt.tight_layout()
plt.savefig('funnel_chart_detailed_fixed.png', dpi=300, bbox_inches='tight')
print("Detailed funnel chart saved as 'funnel_chart_detailed_fixed.png'")
plt.show()

print("\n" + "="*60)
print("BUG FIXES IMPLEMENTED:")
print("="*60)
print("1. ✅ Added missing imports (pandas, matplotlib, numpy)")
print("2. ✅ Added robust error handling for NaN/empty school names")
print("3. ✅ Implemented case-insensitive school name matching")
print("4. ✅ Fixed proper ordering of ranking categories (Top10 → Top30 → Top50 → Others)")
print("5. ✅ Enhanced visualization with grids and better formatting")
print("6. ✅ Added comprehensive statistics output")
print("7. ✅ Created both basic and detailed funnel charts")
print("8. ✅ Used English labels to avoid font compatibility issues")
print("9. ✅ Added color-coded admission rate visualization")
print("10. ✅ Included value labels on all charts for better readability")
print("11. ✅ Added proper documentation and comments")
print("12. ✅ Implemented defensive programming practices")
print("="*60)