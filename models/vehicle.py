"""
Vehicle Model
"""

from datetime import datetime


class Vehicle:

    # Vehicle Types
    CAR = "CAR"
    MOTORCYCLE = "MOTORCYCLE"
    EV_CAR = "EV_CAR"

    def __init__(
        self,
        license_plate,
        owner_name,
        vehicle_type,
        registration_date=None
    ):

        self.license_plate = license_plate
        self.owner_name = owner_name
        self.vehicle_type = vehicle_type

        self.registration_date = (
            registration_date
            if registration_date
            else datetime.now().isoformat()
        )

    def to_dict(self):

        return {
            "license_plate": self.license_plate,
            "owner_name": self.owner_name,
            "vehicle_type": self.vehicle_type,
            "registration_date": self.registration_date
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            license_plate=data["license_plate"],
            owner_name=data["owner_name"],
            vehicle_type=data["vehicle_type"],
            registration_date=data.get("registration_date")
        )

    def is_ev(self):
        return self.vehicle_type == self.EV_CAR

    def __str__(self):

        return (
            f"Vehicle("
            f"Plate={self.license_plate}, "
            f"Owner={self.owner_name}, "
            f"Type={self.vehicle_type}"
            f")"
        )