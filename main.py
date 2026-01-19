import argparse
import datetime

from heliocentric_plot import plot_heliocentric_constellation
from heliocentric_animation import animate_heliocentric_solar_system
from geocentric_plot import plot_geocentric_constellation
from geocentric_animation import animate_geocentric_solar_system

def main():
    parser = argparse.ArgumentParser(description="Scientific Programming Lab: Planetenbewegung Simulation")
    parser.add_argument('--heliocentric-plot', action='store_true', help='Show heliocentric plot for Feb 28, 2026')
    parser.add_argument('--heliocentric-animation', action='store_true', help='Show heliocentric animation for 2026')
    parser.add_argument('--geocentric-plot', action='store_true', help='Show geocentric plot for Feb 25, 2025')
    parser.add_argument('--geocentric-animation', action='store_true', help='Show geocentric animation for 2025')
    parser.add_argument('--all', action='store_true', help='Run all simulations (plots and animations)')

    args = parser.parse_args()

    if args.heliocentric_plot or args.all:
        print("Ein heliozentrisches Modell zum 28. Februar 2026 wird generiert...")
        plot_heliocentric_constellation(datetime.date(2026, 2, 28))

    if args.heliocentric_animation or args.all:
        print("Ein heliozentrisches Modell zum 28. Februar 2026 wird generiert...")
        animate_heliocentric_solar_system()

    if args.geocentric_plot or args.all:
        print("Ein geozentrisches Modell zum 25. Februar 2025 wird generiert...")
        plot_geocentric_constellation(datetime.date(2025, 2, 25))

    if args.geocentric_animation or args.all:
        print("Ein geozentrisches Modell für 2025 wird generiert...")
        animate_geocentric_solar_system()

    if not (args.heliocentric_plot or args.heliocentric_animation or \
            args.geocentric_plot or args.geocentric_animation or args.all):
        print("Keine simulation gewählt. Nutzen Sie --help für mehrere Optionen.")

if __name__ == '__main__':
    main()
