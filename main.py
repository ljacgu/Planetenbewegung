import argparse
import datetime

# Import functions from other modules
from heliocentric_plot import plot_heliocentric_constellation
from heliocentric_animation import animate_heliocentric_solar_system
from geocentric_plot import plot_geocentric_constellation
from geocentric_animation import animate_geocentric_solar_system

def main():
    parser = argparse.ArgumentParser(description="Scientific Programming Lab: Planetary Motion Simulation")
    parser.add_argument('--heliocentric-plot', action='store_true', help='Show heliocentric plot for Feb 28, 2026')
    parser.add_argument('--heliocentric-animation', action='store_true', help='Show heliocentric animation for 2026')
    parser.add_argument('--geocentric-plot', action='store_true', help='Show geocentric plot for Feb 25, 2025')
    parser.add_argument('--geocentric-animation', action='store_true', help='Show geocentric animation for 2025')
    parser.add_argument('--all', action='store_true', help='Run all simulations (plots and animations)')

    args = parser.parse_args()

    if args.heliocentric_plot or args.all:
        print("Generating heliocentric plot for Feb 28, 2026...")
        plot_heliocentric_constellation(datetime.date(2026, 2, 28))

    if args.heliocentric_animation or args.all:
        print("Generating heliocentric animation for 2026...")
        animate_heliocentric_solar_system()

    if args.geocentric_plot or args.all:
        print("Generating geocentric plot for Feb 25, 2025...")
        plot_geocentric_constellation(datetime.date(2025, 2, 25))

    if args.geocentric_animation or args.all:
        print("Generating geocentric animation for 2025...")
        animate_geocentric_solar_system()

    if not (args.heliocentric_plot or args.heliocentric_animation or \
            args.geocentric_plot or args.geocentric_animation or args.all):
        print("No simulation selected. Use --help for options.")

if __name__ == '__main__':
    main()
