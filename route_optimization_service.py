import math

class RouteOptimizationService:
    def __init__(self):
        pass

    def haversine_distance(self, lat1, lon1, lat2, lon2):
        R = 6371  # km
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)

        a = (math.sin(dlat / 2) ** 2 +
             math.cos(math.radians(lat1)) *
             math.cos(math.radians(lat2)) *
             math.sin(dlon / 2) ** 2)

        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return R * c

    def compute_best_route(self, ambulance, emergency):
        distance_km = self.haversine_distance(
            ambulance.latitude,
            ambulance.longitude,
            emergency.latitude,
            emergency.longitude
        )

        estimated_time_min = (distance_km / 40) * 60  # avg 40 km/h

        return {
            "distance_km": round(distance_km, 2),
            "estimated_time_min": round(estimated_time_min, 1),
            "route_type": "optimized-shortest-path"
        }
