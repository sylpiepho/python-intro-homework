
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

def create_region_population_chart(countries, output_file="region_population.png"):
    """Create a bar chart showing total population by region."""

    region_populations = {}

    for country in countries:
        region = country.get("region", "Unknown")
        population = country.get("population", 0)

        if not isinstance(population, (int, float)) or population < 0:
            continue

        region_populations[region] = (
            region_populations.get(region, 0) + population
        )

    if not region_populations:
        print("No population data available to create a chart.")
        return None

    regions = list(region_populations.keys())
    populations = list(region_populations.values())

    plt.figure(figsize=(10, 6))
    plt.bar(regions, populations)

    plt.title("Total Population by World Region")
    plt.xlabel("World Region")
    plt.ylabel("Total Population (billions)")
    plt.xticks(rotation=30, ha="right")

    # Display population in billions for readability.
    plt.gca().yaxis.set_major_formatter(
    FuncFormatter(lambda value, position: f"{value / 1_000_000_000:.1f}")
    )

    plt.tight_layout()
    plt.savefig(output_file)
    plt.close()

    print(f"Chart saved as {output_file}")
    return output_file
