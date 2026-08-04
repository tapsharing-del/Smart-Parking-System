"""
Charging Session Model
"""

from datetime import datetime
import uuid


class ChargingSession:

    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"

    def __init__(
        self,
        parking_session_id,
        start_meter,
        charging_session_id=None,
        start_time=None,
        end_time=None,
        end_meter=None,
        energy_cost=0.0,
        status=ACTIVE
    ):

        self.charging_session_id = (
            charging_session_id
            if charging_session_id
            else str(uuid.uuid4())
        )

        self.parking_session_id = parking_session_id

        self.start_time = (
            start_time
            if start_time
            else datetime.now().isoformat()
        )

        self.end_time = end_time

        self.start_meter = start_meter
        self.end_meter = end_meter

        self.energy_cost = energy_cost

        self.status = status

    def stop_charging(self, end_meter):
        """
        Stop the charging session.
        """

        self.end_time = datetime.now().isoformat()
        self.end_meter = end_meter
        self.status = self.COMPLETED

    def calculate_cost(self, kwh_rate):
        """
        Energy Cost = (End Meter - Start Meter) × kWh Rate
        """

        if self.end_meter is None:
            return 0.0

        energy_used = self.end_meter - self.start_meter

        if energy_used < 0:
            raise ValueError(
                "End meter cannot be less than start meter."
            )

        self.energy_cost = energy_used * kwh_rate

        return self.energy_cost

    def energy_used(self):
        """
        Returns total kWh consumed.
        """

        if self.end_meter is None:
            return 0.0

        return self.end_meter - self.start_meter

    def is_active(self):
        return self.status == self.ACTIVE

    def to_dict(self):

        return {
            "charging_session_id": self.charging_session_id,
            "parking_session_id": self.parking_session_id,
            "start_time": self.start_time,
            "end_time": self.end_time,
            "start_meter": self.start_meter,
            "end_meter": self.end_meter,
            "energy_cost": self.energy_cost,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            parking_session_id=data["parking_session_id"],
            charging_session_id=data["charging_session_id"],
            start_time=data["start_time"],
            end_time=data.get("end_time"),
            start_meter=data["start_meter"],
            end_meter=data.get("end_meter"),
            energy_cost=data.get("energy_cost", 0.0),
            status=data.get("status", cls.ACTIVE)
        )

    def __str__(self):

        return (
            f"ChargingSession("
            f"Session={self.charging_session_id}, "
            f"ParkingSession={self.parking_session_id}, "
            f"Status={self.status}, "
            f"Energy Cost={self.energy_cost}"
            f")"
        )