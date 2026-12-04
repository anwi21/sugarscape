import matplotlib.pyplot as plt
import os

from plot import parseDataset, findMeans

experiments = {
    "baseline": "Original Sugarscape",
    "conway": "Conway",
    "aging": "Aging",
    "metabolism": "Metabolism",
    "full": "Full",
    "conwayNoAgents": "Creatures Only"
}

models = ["none", "bentham"]

metrics = {
    "population": "Mean Agent Population",
    "survivingSocieties": "Proportion of Surviving Societies",
    "meanValidMoves": "Mean Valid Moves",
    "meanMoveRank": "Mean Move Rank",
    "meanWealth": "Mean Agent Wealth"
}

colors = {
    "baseline": "darkgrey",
    "conway": "lightblue",
    "aging": "lightgreen",
    "metabolism": "orange",
    "full": "lightpink",
    "conwayNoAgents": "maroon"
}

totalTimesteps = 500

def loadDataset(experiment):
    dataset = {}

    experimentModels = models

    if experiment == "conwayNoAgents":
        experimentModels = ["none"]

    for model in experimentModels:
        dataset[model] = {
            "runs": 0,
            "extinct": 0,
            "worse": 0,
            "better": 0,
            "timesteps": 0,
            "aggregates": {},
            "firstQuartiles": {},
            "thirdQuartiles": {},
            "standardDeviations": {},
            "metrics": {}
        }

    path = f"data/results/{experiment}/"

    dataset = parseDataset(
        path, dataset, totalTimesteps, "mean"
    )

    dataset = findMeans(dataset, totalTimesteps)

    return dataset

def generateComparisonPlot(datasets, model, metric):
    fig, ax = plt.subplots(figsize=(10, 6))

    for experiment in datasets:
        currentModel = model
        lineStyle = "-"

        if experiment == "conwayNoAgents":
            if metric != "creaturePopulation":
                continue

            currentModel = "none"
            lineStyle = "--"

        values = datasets[experiment][currentModel]["aggregates"][metric]

        ax.plot(
            range(totalTimesteps + 1),
            values,
            label=experiments[experiment],
            color=colors[experiment],
            linestyle=lineStyle
        )

    ax.set_xlabel("Timestep")
    ax.set_ylabel(metrics[metric])
    ax.set_title(f"{model.capitalize()} - {metrics[metric]}")
    ax.set_ylim(bottom=0)
    if metric == "survivingSocieties":
        ax.set_ylim(0, 1.05)
    ax.legend()
    ax.grid(alpha=0.2)

    outputPath = "plots/graphs/comparison"
    os.makedirs(outputPath, exist_ok=True)

    fig.tight_layout()
    fig.savefig(f"{outputPath}/{model}_{metric}.pdf")
    plt.close(fig)

if __name__ == "__main__":
    datasets = {}

    for experiment in experiments:

        print(f"\nLoading {experiment}")
        datasets[experiment] = loadDataset(experiment)

    for model in models:
        for metric in metrics:
            generateComparisonPlot(datasets, model, metric)

    print("Comparison graphs generated!")