"""
Parking Session Model
"""

from datetime import datetime
import math
import uuid


class ParkingSession:

    ACTIVE = "ACTIVE"
    COMPLETED = "COMPLETED"

    def __init__(
        self,
        license_plate,
        spot_id,
        lot_id,
        session_id=None,
        check_in_time=None,
        check_out_time=None,
        parking_fee=0.0,
        status=ACTIVE
    ):

        self.session_id = (
            session_id
            if session_id
            else str(uuid.uuid4())
        )

        self.license_plate = license_plate
        self.spot_id = spot_id
        self.lot_id = lot_id

        self.check_in_time = (
            check_in_time
            if check_in_time
            else datetime.now().isoformat()
        )

        self.check_out_time = check_out_time

        self.parking_fee = parking_fee

        self.status = status

    def complete_session(self):
        """
        Mark the parking session as completed.
        """

        self.check_out_time = datetime.now().isoformat()
        self.status = self.COMPLETED

    def calculate_fee(self, hourly_rate):
        """
        Billing Rules

        • First 10 minutes = Free
        • Round up to next full hour
        • After 24 hours, overtime is charged at 1.5x
        """

        if self.check_out_time is None:
            return 0.0

        start = datetime.fromisoformat(self.check_in_time)
        end = datetime.fromisoformat(self.check_out_time)

        duration = end - start

        minutes = duration.total_seconds() / 60

        # Grace Period
        if minutes <= 10:
            self.parking_fee = 0.0
            return self.parking_fee

        hours = math.ceil(minutes / 60)

        # Normal Billing
        if hours <= 24:
            self.parking_fee = hours * hourly_rate
            return self.parking_fee

        # Overtime Billing
        normal_fee = 24 * hourly_rate

        overtime_hours = hours - 24

        overtime_fee = (
            overtime_hours *
            hourly_rate *
            1.5
        )

        self.parking_fee = normal_fee + overtime_fee

        return self.parking_fee

    def duration_hours(self):
        """
        Returns parking duration in hours.
        """

        if self.check_out_time is None:
            return 0

        start = datetime.fromisoformat(self.check_in_time)
        end = datetime.fromisoformat(self.check_out_time)

        return (
            end - start
        ).total_seconds() / 3600

    def is_active(self):
        return self.status == self.ACTIVE

    def to_dict(self):

        return {
            "session_id": self.session_id,
            "license_plate": self.license_plate,
            "spot_id": self.spot_id,
            "lot_id": self.lot_id,
            "check_in_time": self.check_in_time,
            "check_out_time": self.check_out_time,
            "parking_fee": self.parking_fee,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            license_plate=data["license_plate"],
            spot_id=data["spot_id"],
            lot_id=data["lot_id"],
            session_id=data["session_id"],
            check_in_time=data["check_in_time"],
            check_out_time=data.get("check_out_time"),
            parking_fee=data.get("parking_fee", 0.0),
            status=data.get("status", cls.ACTIVE)
        )

    def __str__(self):

        return (
            f"ParkingSession("
            f"Session={self.session_id}, "
            f"Vehicle={self.license_plate}, "
            f"Spot={self.spot_id}, "
            f"Status={self.status}, "
            f"Fee={self.parking_fee}"
            f")"
        )