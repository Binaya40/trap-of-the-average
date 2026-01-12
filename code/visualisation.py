import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1. SETUP & STYLE
# Use a clean, professional theme compatible with all versions
sns.set_theme(style="whitegrid")
plt.rcParams.update({'font.size': 10, 'figure.titlesize': 14})

# Professional color palette mapping
colors = {
    'Farmer': '#d9534f', 'Shopkeeper': '#5cb85c', 'Average': '#777777',
    'Control': '#fa8072', 'Treated': '#56B4E9', 
    'Farmer_Treated': '#005f73', 'Farmer_Control': '#94d2bd', 
    'Shopkeeper_Treated': '#ae2012', 'Shopkeeper_Control': '#ee9b00'
}

def load_and_prepare_data(filepath):
    """Loads the CSV and adds descriptive grouping labels."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Could not find {filepath}. Please ensure the CSV is in the same folder.")
    
    df = pd.read_csv(filepath)
    df['group'] = np.where(df['x1'] == 1, 'Farmer', 'Shopkeeper')
    df['status'] = np.where(df['t'] == 1, 'Treated', 'Control')
    return df

def run_analysis_and_plots(df):
    """Generates all four figures for the blog post."""
    
    # Pre-calculations for annotations
    fdf = df[df['group'] == 'Farmer']
    sdf = df[df['group'] == 'Shopkeeper']
    
    # ATE Calculations
    ate = df[df['status']=='Treated']['y1'].mean() - df[df['status']=='Control']['y1'].mean()
    ate_farmer = fdf[fdf['status']=='Treated']['y1'].mean() - fdf[fdf['status']=='Control']['y1'].mean()
    ate_shop = sdf[sdf['status']=='Treated']['y1'].mean() - sdf[sdf['status']=='Control']['y1'].mean()
    
    # Risk Calculations (Probability of income loss)
    risk_fc = (fdf[fdf['status']=='Control']['y2'] < 0).mean() * 100
    risk_ft = (fdf[fdf['status']=='Treated']['y2'] < 0).mean() * 100
    risk_sc = (sdf[sdf['status']=='Control']['y2'] < 0).mean() * 100
    risk_st = (sdf[sdf['status']=='Treated']['y2'] < 0).mean() * 100
    
    # Return Calculations
    pct_sc = sdf[sdf['status']=='Control']['y3'].mean()
    pct_st = sdf[sdf['status']=='Treated']['y3'].mean()
    pct_fc = fdf[fdf['status']=='Control']['y3'].mean()
    pct_ft = fdf[fdf['status']=='Treated']['y3'].mean()

    # --- FIGURE 1: THE MISLEADING AVERAGE ---
    fig1, ax1 = plt.subplots(figsize=(9, 6))
    names = ['Overall', 'Farmer', 'Shopkeeper']
    ates = [ate, ate_farmer, ate_shop]
    bars = ax1.bar(names, ates, color=[colors['Average'], colors['Farmer'], colors['Shopkeeper']], alpha=0.7)
    ax1.bar_label(bars, padding=3, fmt='$ %.2f', fontweight='bold')
    ax1.set_ylabel('Average Income Gain ($) After 6 Months')
    ax1.set_title("The Trap of the Average: One Number, Two Realities", pad=20)
    plt.tight_layout()
    fig1.savefig('fig1_average_effect.png', dpi=300)

    # --- FIGURE 2: THE DISTRIBUTION SHIFT ---
    fig2, ax2 = plt.subplots(figsize=(9, 6))
    # Plot Farmers
    sns.kdeplot(data=fdf[fdf['status']=='Control'], x='y1', color=colors['Farmer_Control'], 
                label='Farmer (Control)', fill=True, alpha=0.3, ax=ax2)
    sns.kdeplot(data=fdf[fdf['status']=='Treated'], x='y1', color=colors['Farmer_Treated'], 
                label='Farmer (Treated)', fill=True, alpha=0.3, ax=ax2)
    # Plot Shopkeepers
    sns.kdeplot(data=sdf[sdf['status']=='Control'], x='y1', color=colors['Shopkeeper_Control'], 
                label='Shopkeeper (Control)', fill=True, alpha=0.3, ax=ax2)
    sns.kdeplot(data=sdf[sdf['status']=='Treated'], x='y1', color=colors['Shopkeeper_Treated'], 
                label='Shopkeeper (Treated)', fill=True, alpha=0.3, ax=ax2)

    # Text Annotate
    ax2.text(1800, 0.00034, "Farmer (No Shift): The Safety Net at work", fontsize=10)
    ax2.text(5000, 0.00018, "Shopkeeper (Massive Shift): The Catalyst at work", fontsize=10)

    ax2.set_ylabel('')
    ax2.set_yticks([])
    ax2.set_xlim(-500, 10000)
    ax2.set_xlabel('Monthly Business Income ($)')
    ax2.set_title("Same Grant, Different Worlds: Income Distribution", pad=15)
    ax2.legend(frameon=False)
    plt.tight_layout()
    fig2.savefig('fig2_distributions.png', dpi=300)

    # --- FIGURE 3: THE BUFFER VS BOOST (Slope Chart) ---
    fig3, ax3 = plt.subplots(figsize=(9, 6))
    avg_y2 = df.groupby(['group', 'status'])['y2'].mean().reset_index()
    sns.pointplot(data=avg_y2, x='status', y='y2', hue='group', palette=[colors['Farmer'], colors['Shopkeeper']], markers="o", linestyles="-", ax=ax3)
    
    ax3.set_ylabel('Absolute Income Change ($)')
    ax3.text(0.35, ate_shop, "BOOST (Investment)", color=colors['Shopkeeper'], fontweight='bold', fontsize=12)
    ax3.text(0.5, ate_farmer + 50, "BUFFER (Debt/Safety)", color=colors['Farmer'], fontweight='bold', fontsize=12)
    
    # Add Risk Reduction Box
    risk_text = (f"Risk of Loss (Farmer): {risk_fc:.1f}% → {risk_ft:.1f}%\n"
                 f"Risk of Loss (Shopkeeper): {risk_sc:.1f}% → {risk_st:.1f}%")
    ax3.text(-0.4, ax3.get_ylim()[1]*0.9, risk_text, fontsize=9, bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    ax3.set_xlabel('')
    ax3.set_title("The Buffer vs. The Boost", pad=15)
    plt.tight_layout()
    fig3.savefig('fig3_slope_chart.png', dpi=300)

    # --- FIGURE 4: THE SPREAD OF SUCCESS (Boxplot) ---
    fig4, ax4 = plt.subplots(figsize=(9, 6))
    sns.boxplot(data=df, x='group', y='y3', hue='status', palette=[colors['Control'], colors['Treated']], ax=ax4)
    
    # Annotate with percentages
    ax4.text(-0.4, ax4.get_ylim()[1]*0.8, f"Shopkeeper Return:\nControl: {pct_sc:.1f}%\nTreated: {pct_st:.1f}%", fontsize=9, bbox=dict(boxstyle='round', facecolor='white'))
    ax4.text(0.1, ax4.get_ylim()[1]*0.8, f"Farmer Return:\nControl: {pct_fc:.1f}%\nTreated: {pct_ft:.1f}%", fontsize=9, bbox=dict(boxstyle='round', facecolor='white'))
    
    ax4.set_ylabel('Percentage Change in Income')
    ax4.set_xlabel('')
    ax4.set_title("The Spread of Success: Individual Variation", pad=15)
    plt.tight_layout()
    fig4.savefig('fig4_boxplot.png', dpi=300)

if __name__ == "__main__":
    # Ensure the script runs from the correct directory
    DATA_PATH = "heterogeneity_data.csv"
    
    print("Starting analysis...")
    dataset = load_and_prepare_data(DATA_PATH)
    run_analysis_and_plots(dataset)
    print("Success! Figures 1-4 have been saved to your directory.")