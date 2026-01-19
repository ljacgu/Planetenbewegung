import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import datetime
from celestial_body import planets

def animate_heliocentric_solar_system():
    fig_anim, ax_anim = plt.subplots(figsize=(8, 8))

    def animate(frame):
        ax_anim.clear()
        date = datetime.date(2026, 1, 1) + datetime.timedelta(days=frame)
        
        # Die Sonne einplanen
        ax_anim.plot(0, 0, 'o', color='yellow', markersize=15, label='Sonne')
        
        # Bahnen und Planeten einzeichnen
        for name, planet in planets.items():
            if planet.radius > 2: # Für diese Animation werden nur die inneren Planeten angezeigt.
                continue
            orbit = plt.Circle((0, 0), planet.radius, color=planet.color, fill=False, linestyle='--')
            ax_anim.add_artist(orbit)
            x, y = planet.get_position_2d(date)
            ax_anim.plot(x, y, 'o', color=planet.color, markersize=8, label=name)

        # Diagrammeigenschaften festlegen
        ax_anim.set_aspect('equal')
        ax_anim.set_xlim(-2, 2)
        ax_anim.set_ylim(-2, 2)
        ax_anim.set_title(f'Solarsystem im Jahr 2026 - Tag: {frame+1}')
        ax_anim.set_xlabel('X (AU)')
        ax_anim.set_ylabel('Y (AU)')
        ax_anim.grid(True)
        ax_anim.legend(bbox_to_anchor=(1.05, 1), loc='upper left')

    # Create Animation
    # Animation läuft 365 frames (365 Tage im Jahr)
    anim = FuncAnimation(fig_anim, animate, frames=365, interval=40, blit=False)

    plt.show()

if __name__ == '__main__':
    animate_heliocentric_solar_system()
