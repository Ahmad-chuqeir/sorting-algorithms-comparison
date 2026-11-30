import csv
import matplotlib.pyplot as plt
from pathlib import Path

with open('results.csv', newline='') as f:
    rows = list(csv.DictReader(f))
Path('figures').mkdir(exist_ok=True)
for kind in ('random', 'sorted', 'partially sorted'):
    fig, ax = plt.subplots(figsize=(7, 4))
    for algorithm in ('HeapSort', 'PowerSort'):
        data = [r for r in rows if r['input'] == kind and r['algorithm'] == algorithm]
        ax.plot([int(r['n']) for r in data], [float(r['median_ms']) for r in data], marker='o', label=algorithm)
    ax.set(xscale='log', yscale='log', xlabel='Number of elements', ylabel='Median runtime (ms)', title=f'Runtime comparison – {kind} input')
    ax.grid(True, alpha=.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig('figures/' + kind.replace(' ', '_') + '.png', dpi=160)
    plt.close(fig)
