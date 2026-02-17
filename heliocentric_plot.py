import matplotlib.pyplot as plt # type: ignore
import datetime
from celestial_body import planets

def plot_heliocentric_constellation(sim_date):
    if not isinstance(sim_date, datetime.date):
        raise TypeError("Simulation date must be a datetime.date object.")
    fig, ax = plt.subplots(figsize=(10, 10))

    # Plot the Sun
    ax.plot(0, 0, 'o', color='yellow', markersize=15, label='Sun')

    # Plot each planet and its orbit
    for name, planet in planets.items():
        # Plot the orbit
        orbit = plt.Circle((0, 0), planet.radius, color=planet.color, fill=False, linestyle='--')
        ax.add_artist(orbit)
        
        # Get and plot the planet's position
        x, y = planet.get_position_2d(sim_date)
        ax.plot(x, y, 'o', color=planet.color, markersize=8, label=name)
        ax.text(x, y, f' {name}', color='black', fontsize=9)

    # Set plot limits and labels
    ax.set_aspect('equal')
    # Limit the view to the inner planets for better visibility
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_title(f'Heliozentrisches Modell am {sim_date.strftime("%Y-%m-%d")}')
    ax.set_xlabel('X (AU)')
    ax.set_ylabel('Y (AU)')
    ax.grid(True)

    # Create a legend for the inner solar system
    handles, labels = ax.get_legend_handles_labels()
    inner_planets_legend = [h for h, l in zip(handles, labels) if l in ['Sun', 'Mercury', 'Venus', 'Earth', 'Mars']]
    ax.legend(handles=inner_planets_legend, bbox_to_anchor=(1.05, 1), loc='upper left')

    plt.show()

    # Plot for the entire solar system
    fig_full, ax_full = plt.subplots(figsize=(12, 12))
    ax_full.plot(0, 0, 'o', color='yellow', markersize=15, label='Sun')
    for name, planet in planets.items():
        orbit = plt.Circle((0, 0), planet.radius, color=planet.color, fill=False, linestyle='--')
        ax_full.add_artist(orbit)
        x, y = planet.get_position_2d(sim_date)
        ax_full.plot(x, y, 'o', color=planet.color, markersize=8, label=name)

    ax_full.set_aspect('equal')
    ax_full.set_xlim(-32, 32)
    ax_full.set_ylim(-32, 32)
    ax_full.set_title(f'Solar System am {sim_date.strftime("%Y-%m-%d")}')
    ax_full.set_xlabel('X (AU)')
    ax_full.set_ylabel('Y (AU)')
    ax_full.grid(True)
    ax_full.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

if __name__ == '__main__':
    sim_date = datetime.date(2026, 2, 28)
    plot_heliocentric_constellation(sim_date)
