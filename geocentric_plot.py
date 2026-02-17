import matplotlib.pyplot as plt # type: ignore
import datetime
from celestial_body import planets

def plot_geocentric_constellation(geocentric_date):
    if not isinstance(geocentric_date, datetime.date):
        raise TypeError("Geocentric date must be a datetime.date object.")
    # Get Earth's position on this date
    earth_x, earth_y = planets['Earth'].get_position_2d(geocentric_date)

    fig_geo, ax_geo = plt.subplots(figsize=(10, 10))

    # Plot Earth at the center
    ax_geo.plot(0, 0, 'o', color='blue', markersize=15, label='Earth')

    # Calculate and plot geocentric positions of other bodies
    for name, planet in planets.items():
        if name == 'Earth':
            continue
        
        helio_x, helio_y = planet.get_position_2d(geocentric_date)
        geo_x = helio_x - earth_x
        geo_y = helio_y - earth_y
        ax_geo.plot(geo_x, geo_y, 'o', color=planet.color, markersize=8, label=name)
        ax_geo.text(geo_x, geo_y, f' {name}', color='black', fontsize=9)

    # Also plot the Sun's geocentric position
    sun_geo_x, sun_geo_y = -earth_x, -earth_y
    ax_geo.plot(sun_geo_x, sun_geo_y, 'o', color='yellow', markersize=12, label='Sun')
    ax_geo.text(sun_geo_x, sun_geo_y, ' Sun', color='black', fontsize=9)

    ax_geo.set_aspect('equal')
    ax_geo.set_xlim(-2, 2)
    ax_geo.set_ylim(-2, 2)
    ax_geo.set_title(f'Geozentrisches Modell am {geocentric_date.strftime("%Y-%m-%d")}')
    ax_geo.set_xlabel('X (AU) relative to Earth')
    ax_geo.set_ylabel('Y (AU) relative to Earth')
    ax_geo.grid(True)
    ax_geo.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

if __name__ == '__main__':
    geocentric_date = datetime.date(2025, 2, 25)
    plot_geocentric_constellation(geocentric_date)
