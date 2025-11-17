import matplotlib.pyplot as plt
from scipy import stats
import seaborn as sns
import pandas as pd
import numpy as np

plt.rcParams.update({'font.family': 'Candara', 'font.style': 'normal', 'font.size': 11})

def plot_histogram(ax, df, variable):
    n, bins, patches = ax.hist(df[variable], edgecolor='k', linewidth=0.1, alpha=1)
    for i in range(len(patches)): patches[i].set_facecolor(plt.cm.viridis(n[i] / max(n)))
    ax.set_title(f"{variable} Distribution", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_xlabel(variable, size=8, labelpad=10)
    ax.set_ylabel('Counts', size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)

def plot_boxplot(ax, df, group_col, variable, palette='tab10'):
    sns.boxplot(data=df, x=group_col, y=variable, ax=ax, hue=group_col, linewidth=0.6, palette=palette)
    ax.set_title(f"{variable} Across {group_col}", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_ylabel(variable, size=8, labelpad=10)
    ax.set_xlabel(group_col, size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)
    
def plot_kde(ax, df, group_col, variable, palette='tab10'):
    groups = df[group_col].dropna().unique()
    colors = sns.color_palette(palette, len(groups))
    for color, g in zip(colors, groups):
        data = df.loc[df[group_col] == g, variable].dropna()
        sns.kdeplot(data=data, fill=True, color=color, label=str(g), ax=ax)
    
    ax.set_title(f"{variable} Across {group_col}", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_xlabel(variable, size=8, labelpad=10)
    ax.set_ylabel('Density', size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)
    ax.legend(frameon=False)

def plot_dist(ax, df, variable):
    sns.histplot(df[variable], kde=True, ax=ax, color='skyblue', edgecolor='k')
    ax.set_title(f"{variable} Distribution", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_xlabel(variable, size=8, labelpad=10)
    ax.set_ylabel('Counts', size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)

def plot_violin_swarm(ax, df, group_col, variable, palette='tab10'):
    sns.violinplot(data=df, x=variable, y=group_col, ax=ax, hue=group_col, linewidth=0.6, palette=palette)
    sns.swarmplot(data=df, x=variable, y=group_col, ax=ax, dodge=True, linewidth=0.6, palette=palette)    
    ax.set_title(f"{variable} Across {group_col}", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_xlabel(variable, size=8, labelpad=10)
    ax.set_ylabel('', size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)

def plot_kde_simple(ax, df, variable):
    sns.kdeplot(x=df[variable], ax=ax, fill=True, color='teal')
    ax.set_title(f"{variable} Distribution", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'top']].set_visible(False)
    ax.set_xlabel(variable, size=8, labelpad=10)
    ax.set_ylabel('Density', size=8, labelpad=10)
    ax.grid(linestyle='--', alpha=0.6)
    

def plot_bar(ax, df, group_col, variable, palette='tab10'):
    grouped = df.groupby(group_col)[variable].mean().reset_index().sort_values(by=variable, ascending=False)
    sns.barplot(data=grouped, y=group_col, x=variable, ax=ax, hue=group_col, linewidth=0.5, alpha=1, palette=palette)
    for i, (v, g) in enumerate(zip(grouped[variable], grouped[group_col])):
        ax.text(v, i, f" {v:.2f}", va="center", weight='bold')
        
    ax = axislimit(ax, grouped[variable], buffer=0.05)
    ax.set_title(f" {variable} Across {group_col}", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'bottom']].set_visible(False)
    ax.set_xlabel(variable, loc='left', size=8, labelpad=10)
    ax.set_ylabel('', size=8, labelpad=10)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(linestyle='--', alpha=0.6)

def plot_box_swarm(ax, df, variable):
    sns.boxplot(x=df[variable], ax=ax, color='lightgray')
    sns.swarmplot(x=df[variable], ax=ax, color='dodgerblue', linewidth=0.6)
    ax.set_title(f"{variable} Distribution", fontsize=11, pad=10, fontweight='bold')
    ax.spines[['right', 'left', 'bottom']].set_visible(False)
    ax.set_xlabel(variable, loc='left', size=8, labelpad=10)
    ax.set_ylabel('', size=8, labelpad=10)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(linestyle='--', alpha=0.6)

def plot_qq(ax, df, variable):
    stats.probplot(df[variable], dist="norm", plot=ax)
    ax.spines[['right', 'left', 'bottom']].set_visible(False)
    ax.set_title(f"{variable} Normality", fontsize=11, pad=10, fontweight='bold')
    ax.set_xlabel("Theoretical Quantiles", loc='left', size=8, labelpad=10)
    ax.xaxis.set_ticks_position('top')
    ax.xaxis.set_label_position('top')
    ax.grid(linestyle='--', alpha=0.6)

    
def variable_distribution(df, variable, group_col, palette='tab10'):
    plot_funcs = [
        lambda ax: plot_histogram(ax, df, variable),
        lambda ax: plot_boxplot(ax, df, group_col, variable, palette),
        lambda ax: plot_kde(ax, df, group_col, variable, palette),
        lambda ax: plot_dist(ax, df, variable),
        lambda ax: plot_violin_swarm(ax, df, group_col, variable, palette),
        lambda ax: plot_kde_simple(ax, df, variable),
        lambda ax: plot_bar(ax, df, group_col, variable, palette),
        lambda ax: plot_box_swarm(ax, df, variable),
        lambda ax: plot_qq(ax, df, variable)
    ]

    rows, cols = 3, 3
    fig, axes = plt.subplots(rows, cols, figsize=(5 * cols, 5 * rows))
    axes = axes.flatten()

    for ax, func in zip(axes, plot_funcs): func(ax)
    plt.tight_layout()
    plt.show()
    print(f"{'='*150}")
    return fig

