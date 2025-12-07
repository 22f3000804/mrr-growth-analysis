"""
MRR Growth Analysis - 2024 Quarterly Performance
Author: 22f3000804@ds.study.iitm.ac.in

This script analyzes Monthly Recurring Revenue (MRR) growth data
and creates visualizations comparing performance against industry targets.
"""

import matplotlib.pyplot as plt
import numpy as np

# MRR Growth Data - 2024 Quarterly
quarters = ['Q1', 'Q2', 'Q3', 'Q4']
mrr_growth = [7.18, 4.45, 5.62, 11.04]
industry_target = 15

# Calculate average
average_mrr = np.mean(mrr_growth)
print(f"=" * 60)
print("MRR GROWTH ANALYSIS - 2024")
print(f"=" * 60)
print(f"\nQuarterly MRR Growth:")
for q, growth in zip(quarters, mrr_growth):
    print(f"  {q}: {growth}%")
print(f"\nAverage MRR Growth: {average_mrr:.2f}%")
print(f"Industry Target: {industry_target}%")
print(f"Gap to Target: {industry_target - average_mrr:.2f} percentage points")
print(f"\n" + "=" * 60)

# Create visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle('MRR Growth Analysis - 2024 Quarterly Performance\nAuthor: 22f3000804@ds.study.iitm.ac.in', 
             fontsize=14, fontweight='bold', y=1.02)

# Plot 1: Quarterly Trend with Target Line
ax1 = axes[0]
colors = ['#3498db' if g < average_mrr else '#2ecc71' for g in mrr_growth]
colors[mrr_growth.index(max(mrr_growth))] = '#27ae60'  # Highlight max
colors[mrr_growth.index(min(mrr_growth))] = '#e74c3c'  # Highlight min

bars = ax1.bar(quarters, mrr_growth, color=colors, edgecolor='black', linewidth=1.2, zorder=3)
ax1.axhline(y=industry_target, color='#e74c3c', linestyle='--', linewidth=2, label=f'Industry Target ({industry_target}%)')
ax1.axhline(y=average_mrr, color='#f39c12', linestyle='-.', linewidth=2, label=f'Average ({average_mrr:.2f}%)')

# Add value labels on bars
for bar, value in zip(bars, mrr_growth):
    height = bar.get_height()
    ax1.annotate(f'{value}%',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 5),
                textcoords="offset points",
                ha='center', va='bottom',
                fontsize=12, fontweight='bold')

ax1.set_xlabel('Quarter', fontsize=12, fontweight='bold')
ax1.set_ylabel('MRR Growth (%)', fontsize=12, fontweight='bold')
ax1.set_title('Quarterly MRR Growth vs Industry Target', fontsize=12, fontweight='bold')
ax1.legend(loc='upper left')
ax1.set_ylim(0, 18)
ax1.grid(axis='y', alpha=0.3, zorder=0)

# Plot 2: Gap Analysis
ax2 = axes[1]
categories = ['Q1', 'Q2', 'Q3', 'Q4', 'Average']
values = mrr_growth + [average_mrr]
gaps = [industry_target - v for v in values]

colors2 = ['#3498db', '#e74c3c', '#3498db', '#2ecc71', '#f39c12']
ax2.barh(categories, values, color=colors2, edgecolor='black', linewidth=1.2, label='Actual Growth', zorder=3)

# Add gap indicators
for i, (val, gap) in enumerate(zip(values, gaps)):
    ax2.annotate(f'+{gap:.2f}% needed',
                xy=(val, i),
                xytext=(5, 0),
                textcoords="offset points",
                ha='left', va='center',
                fontsize=10, color='#e74c3c', fontweight='bold')

ax2.axvline(x=industry_target, color='#e74c3c', linestyle='--', linewidth=2, label=f'Target ({industry_target}%)')
ax2.set_xlabel('MRR Growth (%)', fontsize=12, fontweight='bold')
ax2.set_title('Gap to Industry Target Analysis', fontsize=12, fontweight='bold')
ax2.legend(loc='lower right')
ax2.set_xlim(0, 20)
ax2.grid(axis='x', alpha=0.3, zorder=0)

plt.tight_layout()
plt.savefig('mrr_analysis.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close()

print("\nVisualization saved as 'mrr_analysis.png'")
print("\n" + "=" * 60)
print("KEY RECOMMENDATION")
print("=" * 60)
print("\nSolution: EXPAND INTO NEW MARKET SEGMENTS")
print("\nThis strategy will help achieve the target of 15% by:")
print("  1. Diversifying revenue streams")
print("  2. Accessing untapped growth potential")
print("  3. Leveraging Q4's successful momentum")
print("\n" + "=" * 60)
