"""
Facility Manager.

Responsible for:

- Loading JSON
- Saving JSON
- CRUD Operations
- Parking Sessions
- Charging Sessions
- Report Generation
"""

import json
import os
import tempfile

from exceptions import (
    DuplicateLotError,
    DuplicateSpotError,
    DuplicateLicensePlateError,
    VehicleAlreadyCheckedInError,
    NoCompatibleSpotAvailableError,
    ResourceNotFoundError,
    ValidationError,
    SpotOccupiedError
)

from models.parking_lot import ParkingLot
from models.parking_spot import ParkingSpot
from models.vehicle import Vehicle
from models.parking_session import ParkingSession
from models.charging_session import ChargingSession


class FacilityManager:

    DATA_FOLDER = "data"

    LOTS_FILE = os.path.join(DATA_FOLDER, "lots.json")
    SPOTS_FILE = os.path.join(DATA_FOLDER, "spots.json")
    VEHICLES_FILE = os.path.join(DATA_FOLDER, "vehicles.json")
    PARKING_FILE = os.path.join(DATA_FOLDER, "parking_sessions.json")
    CHARGING_FILE = os.path.join(DATA_FOLDER, "charging_sessions.json")

    def __init__(self):

        os.makedirs(self.DATA_FOLDER, exist_ok=True)

        self.lots = self.load_data(self.LOTS_FILE, ParkingLot)
        self.spots = self.load_data(self.SPOTS_FILE, ParkingSpot)
        self.vehicles = self.load_data(self.VEHICLES_FILE, Vehicle)
        self.parking_sessions = self.load_data(self.PARKING_FILE, ParkingSession)
        self.charging_sessions = self.load_data(self.CHARGING_FILE, ChargingSession)

    def load_data(self, filename, model_class):

        if not os.path.exists(filename):
            with open(filename, "w") as file:
                json.dump({}, file)
            return {}

        with open(filename, "r") as file:
            data = json.load(file)

        return {
            key: model_class.from_dict(value)
            for key, value in data.items()
        }

    def save_data(self, filename, data):

        serializable = {
            key: value.to_dict()
            for key, value in data.items()
        }

        directory = os.path.dirname(filename)

        with tempfile.NamedTemporaryFile(
            mode="w",
            delete=False,
            dir=directory
        ) as temp_file:

            json.dump(
                serializable,
                temp_file,
                indent=4
            )

            temp_name = temp_file.name

        os.replace(temp_name, filename)

    # -----------------------------
    # Parking Lot CRUD
    # -----------------------------

    def add_lot(self, lot_id, name, location):

        if lot_id in self.lots:
            raise DuplicateLotError(
                f"Lot '{lot_id}' already exists."
            )

        lot = ParkingLot(lot_id, name, location)

        self.lots[lot_id] = lot

        self.save_data(self.LOTS_FILE, self.lots)

        return lot

    def get_all_lots(self):
        return list(self.lots.values())

    def get_lot(self, lot_id):

        if lot_id not in self.lots:
            raise ResourceNotFoundError(
                f"Lot '{lot_id}' not found."
            )

        return self.lots[lot_id]

    def delete_lot(self, lot_id):

        lot = self.get_lot(lot_id)

        if lot.spot_ids:
            raise ValidationError(
                "Cannot delete a lot that still contains parking spots."
            )

        del self.lots[lot_id]

        self.save_data(self.LOTS_FILE, self.lots)

    # -----------------------------
    # Parking Spot CRUD
    # -----------------------------

    def add_spot(self, spot_id, lot_id, spot_type, hourly_rate, kwh_rate=0.0):

        if spot_id in self.spots:
            raise DuplicateSpotError(f"Spot '{spot_id}' already exists.")

        lot = self.get_lot(lot_id)

        spot = ParkingSpot(
            spot_id=spot_id,
            lot_id=lot_id,
            spot_type=spot_type,
            status=ParkingSpot.AVAILABLE,
            hourly_rate=hourly_rate,
            kwh_rate=kwh_rate
        )

        self.spots[spot_id] = spot

        lot.spot_ids.append(spot_id)

        self.save_data(self.SPOTS_FILE, self.spots)
        self.save_data(self.LOTS_FILE, self.lots)

        return spot

    def get_all_spots(self):
        return list(self.spots.values())

    def get_spot(self, spot_id):

        if spot_id not in self.spots:
            raise ResourceNotFoundError(f"Spot '{spot_id}' not found.")

        return self.spots[spot_id]

    def update_spot(self, spot_id, status=None, hourly_rate=None, kwh_rate=None):

        spot = self.get_spot(spot_id)

        if status is not None:
            spot.status = status

        if hourly_rate is not None:

            if hourly_rate <= 0:
                raise ValidationError("Hourly rate must be greater than zero.")

            spot.hourly_rate = hourly_rate

        if kwh_rate is not None:

            if kwh_rate <= 0:
                raise ValidationError("kWh rate must be greater than zero.")

            spot.kwh_rate = kwh_rate

        self.save_data(self.SPOTS_FILE, self.spots)

        return spot

    def delete_spot(self, spot_id):

        spot = self.get_spot(spot_id)

        if spot.status == ParkingSpot.OCCUPIED:
            raise SpotOccupiedError(
                "Cannot delete an occupied parking spot."
            )

        lot = self.get_lot(spot.lot_id)

        if spot_id in lot.spot_ids:
            lot.spot_ids.remove(spot_id)

        del self.spots[spot_id]

        self.save_data(self.SPOTS_FILE, self.spots)
        self.save_data(self.LOTS_FILE, self.lots)

# -----------------------------
# Vehicle CRUD
# -----------------------------

def add_vehicle(
    self,
    license_plate,
    owner_name,
    vehicle_type
):

    if license_plate in self.vehicles:

        raise DuplicateLicensePlateError(
            f"Vehicle '{license_plate}' already exists."
        )

    vehicle = Vehicle(
        license_plate=license_plate,
        owner_name=owner_name,
        vehicle_type=vehicle_type
    )

    self.vehicles[license_plate] = vehicle

    self.save_data(
        self.VEHICLES_FILE,
        self.vehicles
    )

    return vehicle


def get_all_vehicles(self):

    return list(
        self.vehicles.values()
    )


def get_vehicle(
    self,
    license_plate
):

    if license_plate not in self.vehicles:

        raise ResourceNotFoundError(
            f"Vehicle '{license_plate}' not found."
        )

    return self.vehicles[license_plate]


def update_vehicle(
    self,
    license_plate,
    owner_name=None,
    vehicle_type=None
):

    vehicle = self.get_vehicle(
        license_plate
    )

    if owner_name is not None:
        vehicle.owner_name = owner_name

    if vehicle_type is not None:
        vehicle.vehicle_type = vehicle_type

    self.save_data(
        self.VEHICLES_FILE,
        self.vehicles
    )

    return vehicle


def delete_vehicle(
    self,
    license_plate
):

    self.get_vehicle(
        license_plate
    )

    for session in self.parking_sessions.values():

        if (
            session.license_plate == license_plate
            and session.status == ParkingSession.ACTIVE
        ):

            raise ValidationError(
                "Vehicle has an active parking session."
            )

    del self.vehicles[
        license_plate
    ]

    self.save_data(
        self.VEHICLES_FILE,
        self.vehicles
    )

# -----------------------------
# Vehicle Check-In
# -----------------------------

def find_available_spot(
    self,
    lot_id,
    vehicle_type
):

    for spot in self.spots.values():

        if spot.lot_id != lot_id:
            continue

        if spot.status != ParkingSpot.AVAILABLE:
            continue

        if (
            vehicle_type == Vehicle.EV_CAR
            and spot.spot_type == ParkingSpot.EV
        ):
            return spot

        if (
            vehicle_type in (
                Vehicle.CAR,
                Vehicle.MOTORCYCLE
            )
            and spot.spot_type == ParkingSpot.REGULAR
        ):
            return spot

    raise NoCompatibleSpotAvailableError(
        "No compatible parking spot available."
    )


def check_in_vehicle(
    self,
    license_plate,
    lot_id
):

    vehicle = self.get_vehicle(
        license_plate
    )

    for session in self.parking_sessions.values():

        if (
            session.license_plate == license_plate
            and session.status == ParkingSession.ACTIVE
        ):

            raise VehicleAlreadyCheckedInError(
                "Vehicle is already checked in."
            )

    spot = self.find_available_spot(
        lot_id,
        vehicle.vehicle_type
    )

    session = ParkingSession(
        license_plate=license_plate,
        spot_id=spot.spot_id,
        lot_id=lot_id
    )

    self.parking_sessions[
        session.session_id
    ] = session

    spot.status = ParkingSpot.OCCUPIED

    self.save_data(
        self.SPOTS_FILE,
        self.spots
    )

    self.save_data(
        self.PARKING_FILE,
        self.parking_sessions
    )

    return session

# -----------------------------
# Vehicle Check-Out
# -----------------------------

def check_out_vehicle(
    self,
    session_id
):

    if session_id not in self.parking_sessions:

        raise ResourceNotFoundError(
            "Parking session not found."
        )

    session = self.parking_sessions[session_id]

    if session.status == ParkingSession.COMPLETED:

        raise ValidationError(
            "Parking session already completed."
        )

    # Cannot checkout while charging

    for charging in self.charging_sessions.values():

        if (
            charging.parking_session_id == session.session_id
            and charging.status == ChargingSession.ACTIVE
        ):

            raise ValidationError(
                "Stop charging before checkout."
            )

    spot = self.get_spot(
        session.spot_id
    )

    session.check_out()

    session.parking_fee = session.calculate_fee(
        spot.hourly_rate
    )

    session.status = ParkingSession.COMPLETED

    spot.status = ParkingSpot.AVAILABLE

    self.save_data(
        self.SPOTS_FILE,
        self.spots
    )

    self.save_data(
        self.PARKING_FILE,
        self.parking_sessions
    )

    return session

# -----------------------------
# EV Charging
# -----------------------------

def start_charging(
    self,
    session_id,
    start_meter
):

    if session_id not in self.parking_sessions:

        raise ResourceNotFoundError(
            "Parking session not found."
        )

    parking_session = self.parking_sessions[session_id]

    spot = self.get_spot(
        parking_session.spot_id
    )

    if spot.spot_type != ParkingSpot.EV:

        raise ValidationError(
            "Charging is only available on EV spots."
        )

    for charging in self.charging_sessions.values():

        if (
            charging.parking_session_id
            == session_id
            and charging.status
            == ChargingSession.ACTIVE
        ):

            raise ValidationError(
                "Charging session already active."
            )

    charging = ChargingSession(
        parking_session_id=session_id,
        start_meter=start_meter
    )

    self.charging_sessions[
        charging.charging_session_id
    ] = charging

    self.save_data(
        self.CHARGING_FILE,
        self.charging_sessions
    )

    return charging


def stop_charging(
    self,
    charging_session_id,
    end_meter
):

    if charging_session_id not in self.charging_sessions:

        raise ResourceNotFoundError(
            "Charging session not found."
        )

    charging = self.charging_sessions[
        charging_session_id
    ]

    if charging.status == ChargingSession.COMPLETED:

        raise ValidationError(
            "Charging session already completed."
        )

    parking = self.parking_sessions[
        charging.parking_session_id
    ]

    spot = self.get_spot(
        parking.spot_id
    )

    charging.stop(
        end_meter,
        spot.kwh_rate
    )

    self.save_data(
        self.CHARGING_FILE,
        self.charging_sessions
    )

    return charging

# -----------------------------
# Vehicle Status
# -----------------------------

def get_vehicle_status(self, license_plate):

    vehicle = self.get_vehicle(license_plate)

    for session in self.parking_sessions.values():

        if (
            session.license_plate == license_plate
            and session.status == ParkingSession.ACTIVE
        ):

            spot = self.get_spot(session.spot_id)

            return {
                "vehicle": vehicle,
                "status": "PARKED",
                "parking_session": session,
                "spot": spot
            }

    return {
        "vehicle": vehicle,
        "status": "NOT_PARKED"
    }

def get_active_sessions(self):

    return [

        session

        for session in self.parking_sessions.values()

        if session.status == ParkingSession.ACTIVE

    ]

def get_vehicle_history(
    self,
    license_plate
):

    self.get_vehicle(
        license_plate
    )

    history = []

    for session in self.parking_sessions.values():

        if session.license_plate == license_plate:

            history.append(session)

    return history

def get_active_charging_sessions(self):

    return [

        session

        for session in self.charging_sessions.values()

        if session.status == ChargingSession.ACTIVE

    ]

def get_charging_history(
    self,
    license_plate
):

    parking_sessions = self.get_vehicle_history(
        license_plate
    )

    session_ids = {

        session.session_id

        for session in parking_sessions

    }

    history = []

    for charging in self.charging_sessions.values():

        if charging.parking_session_id in session_ids:

            history.append(charging)

    return history

def get_charging_history(
    self,
    license_plate
):

    parking_sessions = self.get_vehicle_history(
        license_plate
    )

    session_ids = {

        session.session_id

        for session in parking_sessions

    }

    history = []

    for charging in self.charging_sessions.values():

        if charging.parking_session_id in session_ids:

            history.append(charging)

    return history

# -----------------------------
# Facility Report
# -----------------------------

from datetime import datetime


def generate_report(self):

    total_lots = len(self.lots)

    total_spots = len(self.spots)

    spot_types = {
        ParkingSpot.REGULAR: 0,
        ParkingSpot.HANDICAPPED: 0,
        ParkingSpot.EV: 0
    }

    spot_status = {
        ParkingSpot.AVAILABLE: 0,
        ParkingSpot.OCCUPIED: 0,
        ParkingSpot.OUT_OF_SERVICE: 0
    }

    parking_revenue = 0

    charging_revenue = 0

    session_count = 0

    total_duration = 0

    busiest = {}

    spending = {}

    for spot in self.spots.values():

        spot_types[spot.spot_type] += 1

        spot_status[spot.status] += 1

    for session in self.parking_sessions.values():

        busiest[session.lot_id] = busiest.get(session.lot_id, 0) + 1

        spending.setdefault(
            session.license_plate,
            0
        )

        spending[
            session.license_plate
        ] += session.parking_fee

        parking_revenue += session.parking_fee

        if session.check_out_time:

            start = datetime.fromisoformat(
                session.check_in_time
            )

            end = datetime.fromisoformat(
                session.check_out_time
            )

            total_duration += (
                end - start
            ).total_seconds()

            session_count += 1

    for charging in self.charging_sessions.values():

        charging_revenue += charging.energy_cost

        parking = self.parking_sessions[
            charging.parking_session_id
        ]

        spending[
            parking.license_plate
        ] += charging.energy_cost

    average_hours = 0

    if session_count:

        average_hours = (
            total_duration / session_count
        ) / 3600

    busiest_lot = None

    if busiest:

        busiest_lot = max(
            busiest,
            key=busiest.get
        )

    top3 = sorted(

        spending.items(),

        key=lambda x: x[1],

        reverse=True

    )[:3]

    active_parking = len(

        self.get_active_sessions()

    )

    active_charging = len(

        self.get_active_charging_sessions()

    )

    report = []

    report.append("SMART PARKING REPORT")

    report.append("=" * 50)

    report.append(f"Generated: {datetime.now()}")

    report.append("")

    report.append(f"Total Lots: {total_lots}")

    report.append(f"Total Spots: {total_spots}")

    report.append("")

    report.append("Spot Types")

    for k, v in spot_types.items():

        report.append(f"{k}: {v}")

    report.append("")

    report.append("Spot Status")

    for k, v in spot_status.items():

        report.append(f"{k}: {v}")

    report.append("")

    report.append(
        f"Parking Revenue: {parking_revenue}"
    )

    report.append(
        f"Charging Revenue: {charging_revenue}"
    )

    report.append(
        f"Average Session Hours: {average_hours:.2f}"
    )

    report.append(
        f"Busiest Lot: {busiest_lot}"
    )

    report.append("")

    report.append("Top 3 Vehicles")

    for plate, money in top3:

        report.append(
            f"{plate} : {money}"
        )

    report.append("")

    report.append(
        f"Active Parking Sessions: {active_parking}"
    )

    report.append(
        f"Active Charging Sessions: {active_charging}"
    )

    with open(
        "facility_report.txt",
        "w"
    ) as file:

        file.write(
            "\n".join(report)
        )

    return report

