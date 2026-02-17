import numpy as np  # type: ignore
import datetime

planet_data = {
    'Mercury': {'radius': 0.387, 'period': 88.0, 'inclination': 7.0, 'color': 'gray'},
    'Venus': {'radius': 0.723, 'period': 224.7, 'inclination': 3.4, 'color': 'orange'},
    'Earth': {'radius': 1.0, 'period': 365.25, 'inclination': 0.0, 'color': 'blue'},
    'Mars': {'radius': 1.524, 'period': 687.0, 'inclination': 1.8, 'color': 'red'},
    'Jupiter': {'radius': 5.203, 'period': 4332.5, 'inclination': 1.3, 'color': 'tan'},
    'Saturn': {'radius': 9.537, 'period': 10759, 'inclination': 2.5, 'color': 'gold'},
    'Uranus': {'radius': 19.191, 'period': 30688.5, 'inclination': 0.8, 'color': 'lightblue'},
    'Neptune': {'radius': 30.069, 'period': 60182, 'inclination': 1.8, 'color': 'darkblue'},
}

class CelestialBody:
    """A class to represent a celestial body and calculate its position."""
    def __init__(self, name, data):
        if not isinstance(name, str) or not name:
            raise ValueError("Celestial body name must be a non-empty string.")
        if not isinstance(data, dict):
            raise TypeError("Data for celestial body must be a dictionary.")
        
        required_keys = ['radius', 'period', 'inclination', 'color']
        if not all(key in data for key in required_keys):
            raise ValueError(f"Data dictionary must contain all required keys: {required_keys}")

        if not isinstance(data['radius'], (int, float)) or data['radius'] < 0:
            raise ValueError("Radius must be a non-negative number.")
        if not isinstance(data['period'], (int, float)) or data['period'] <= 0:
            raise ValueError("Period must be a positive number.")
        if not isinstance(data['inclination'], (int, float)):
            raise ValueError("Inclination must be a number.")

        self.name = name
        self.radius = data['radius']  
        self.period = data['period']    
        self.color = data['color']
        self.inclination = np.deg2rad(data['inclination']) 

    def get_position_2d(self, date):
        """Calculates the 2D position in the ecliptic plane for a given date."""
        if not isinstance(date, datetime.date):
            raise TypeError("Date must be a datetime.date object.")
        # For simplicity, we assume the starting position at t=0 (Jan 1, 2026) is at angle 0.
        start_date = datetime.date(2026, 1, 1)
        days = (date - start_date).days
        angle = 2 * np.pi * (days / self.period)
        x = self.radius * np.cos(angle)
        y = self.radius * np.sin(angle)
        return x, y

# Create instances for the planets
planets = {name: CelestialBody(name, data) for name, data in planet_data.items()}

if __name__ == '__main__':
    # Example usage:
    earth = planets['Earth']
    today = datetime.date(2026, 1, 12)
    x, y = earth.get_position_2d(today)
    print(f"Position der Erde am {today}: x={x:.2f} AU, y={y:.2f} AU")
