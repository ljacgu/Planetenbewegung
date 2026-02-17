import matplotlib.pyplot as plt # type: ignore
from matplotlib.animation import FuncAnimation # type: ignore
import datetime
from celestial_body import planets

def animate_geocentric_solar_system():
    fig_geo_anim, ax_geo_anim = plt.subplots(figsize=(8, 8))

    def animate_geo(frame):
        ax_geo_anim.clear()
        date = datetime.date(2025, 1, 1) + datetime.timedelta(days=frame)
        
        # Earth is at the center
        ax_geo_anim.plot(0, 0, 'o', color='blue', markersize=10, label='Earth')
        earth_x, earth_y = planets['Earth'].get_position_2d(date)

        # Plot other bodies
        for name, planet in planets.items():
            if name == 'Earth' or planet.radius > 2: # Inner planets + Sun
                continue
            helio_x, helio_y = planet.get_position_2d(date)
            ax_geo_anim.plot(helio_x - earth_x, helio_y - earth_y, 'o', color=planet.color, markersize=8, label=name)
        
        # Plot Sun
        ax_geo_anim.plot(-earth_x, -earth_y, 'o', color='yellow', markersize=12, label='Sun')

        ax_geo_anim.set_aspect('equal')
        ax_geo_anim.set_xlim(-2, 2)
        ax_geo_anim.set_ylim(-2, 2)
        ax_geo_anim.set_title(f'Geozentrisches Modell in 2025 - Tag: {frame+1}')
        ax_geo_anim.grid(True)
        ax_geo_anim.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

    anim_geo = FuncAnimation(fig_geo_anim, animate_geo, frames=365, interval=40, blit=False)
    plt.show()

if __name__ == '__main__':
    animate_geocentric_solar_system()
