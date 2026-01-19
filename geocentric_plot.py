import matplotlib.pyplot as plt
import datetime
from celestial_body import planets

def plot_geocentric_constellation(geocentric_date):
    # Position von Erde am bestimten Datum 
    erde_x, erde_y = planets['Erde'].get_position_2d(geocentric_date)

    fig_geo, ax_geo = plt.subplots(figsize=(10, 10))

    # Plaziere die Erde im 0,0
    ax_geo.plot(0, 0, 'o', color='blue', markersize=15, label='Erde')

    # Berechnung und Planung der Geozentrischen Positionen von Körper
    for name, planet in planets.items():
        if name == 'Erde':
            continue
        
        helio_x, helio_y = planet.get_position_2d(geocentric_date)
        geo_x = helio_x - erde_x
        geo_y = helio_y - erde_y
        ax_geo.plot(geo_x, geo_y, 'o', color=planet.color, markersize=8, label=name)
        ax_geo.text(geo_x, geo_y, f' {name}', color='black', fontsize=9)

    # Planung der geozentrischen Positionen der Sonne.
    sun_geo_x, sun_geo_y = -erde_x, -erde_y
    ax_geo.plot(sun_geo_x, sun_geo_y, 'o', color='yellow', markersize=12, label='Sonne')
    ax_geo.text(sun_geo_x, sun_geo_y, ' Sonne', color='black', fontsize=9)

    ax_geo.set_aspect('equal')
    ax_geo.set_xlim(-2, 2)
    ax_geo.set_ylim(-2, 2)
    ax_geo.set_title(f'Geozentrisches Modell für {geocentric_date.strftime("%Y-%m-%d")}')
    ax_geo.set_xlabel('X (AU)')
    ax_geo.set_ylabel('Y (AU)')
    ax_geo.grid(True)
    ax_geo.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    plt.show()

if __name__ == '__main__':
    geocentric_date = datetime.date(2025, 2, 25)
    plot_geocentric_constellation(geocentric_date)
