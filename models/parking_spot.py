"""
Parking Spot Model
"""


class ParkingSpot:

    # Spot Types
    REGULAR = "REGULAR"
    HANDICAPPED = "HANDICAPPED"
    EV = "EV"

    # Spot Status
    AVAILABLE = "AVAILABLE"
    OCCUPIED = "OCCUPIED"
    OUT_OF_SERVICE = "OUT_OF_SERVICE"

    def __init__(
        self,
        spot_id,
        lot_id,
        spot_type,
        status=AVAILABLE,
        hourly_rate=0.0,
        kwh_rate=0.0
    ):

        self.spot_id = spot_id
        self.lot_id = lot_id
        self.spot_type = spot_type
        self.status = status
        self.hourly_rate = hourly_rate
        self.kwh_rate = kwh_rate

    def mark_available(self):
        self.status = self.AVAILABLE

    def mark_occupied(self):
        self.status = self.OCCUPIED

    def mark_out_of_service(self):
        self.status = self.OUT_OF_SERVICE

    def to_dict(self):

        return {
            "spot_id": self.spot_id,
            "lot_id": self.lot_id,
            "spot_type": self.spot_type,
            "status": self.status,
            "hourly_rate": self.hourly_rate,
            "kwh_rate": self.kwh_rate
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            spot_id=data["spot_id"],
            lot_id=data["lot_id"],
            spot_type=data["spot_type"],
            status=data.get("status", cls.AVAILABLE),
            hourly_rate=data.get("hourly_rate", 0.0),
            kwh_rate=data.get("kwh_rate", 0.0)
        )

    def __str__(self):

        return (
            f"ParkingSpot("
            f"ID={self.spot_id}, "
            f"Lot={self.lot_id}, "
            f"Type={self.spot_type}, "
            f"Status={self.status}, "
            f"Hourly Rate={self.hourly_rate}, "
            f"kWh Rate={self.kwh_rate}"
            f")"
        )