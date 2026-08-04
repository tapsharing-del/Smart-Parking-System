"""
Smart Parking System

CLI Entry Point
"""

from facility_manager import FacilityManager
from models.parking_spot import ParkingSpot
from models.vehicle import Vehicle


def print_menu():

    print("\n" + "=" * 55)
    print(" Smart Parking Lot & EV Charging Station ")
    print("=" * 55)

    print("1. Add Parking Lot")
    print("2. View Parking Lots")
    print("3. Add Parking Spot")
    print("4. Register Vehicle")
    print("5. Check In Vehicle")
    print("6. Check Out Vehicle")
    print("7. Start Charging Session")
    print("8. Stop Charging Session")
    print("9. Vehicle Status")
    print("10. Active Sessions")
    print("11. Vehicle History")
    print("12. Generate Report")
    print("13. Exit")

    print("=" * 55)


def add_parking_lot(manager):

    print("\n===== Add Parking Lot =====")

    lot_id = input("Lot ID: ").strip()
    name = input("Lot Name: ").strip()
    location = input("Location: ").strip()

    try:
        manager.add_lot(lot_id, name, location)
        print("\nParking lot added successfully!")

    except Exception as e:
        print(f"\nError: {e}")


def view_parking_lots(manager):

    print("\n========== Parking Lots ==========\n")

    if not manager.lots:
        print("No parking lots found.")
        return

    for lot in manager.lots.values():

        print(f"Lot ID      : {lot.lot_id}")
        print(f"Name        : {lot.name}")
        print(f"Location    : {lot.location}")
        print(f"Total Spots : {len(lot.spot_ids)}")

        occupied = 0
        available = 0
        out_of_service = 0

        for spot_id in lot.spot_ids:

            if spot_id not in manager.spots:
                continue

            spot = manager.spots[spot_id]

            if spot.status == ParkingSpot.OCCUPIED:
                occupied += 1

            elif spot.status == ParkingSpot.AVAILABLE:
                available += 1

            elif spot.status == ParkingSpot.OUT_OF_SERVICE:
                out_of_service += 1

        print(f"Available   : {available}")
        print(f"Occupied    : {occupied}")
        print(f"Maintenance : {out_of_service}")
        print("-" * 40)


def add_parking_spot(manager):

    print("\n===== Add Parking Spot =====")

    if not manager.lots:
        print("Please create a parking lot first.")
        return

    print("\nAvailable Lots:")

    for lot in manager.lots.values():
        print(f"- {lot.lot_id} ({lot.name})")

    lot_id = input("\nLot ID: ").strip()
    spot_id = input("Spot ID: ").strip()

    print("\nSpot Types")
    print("1. Regular")
    print("2. Handicapped")
    print("3. EV")

    choice = input("Select type: ").strip()

    if choice == "1":
        spot_type = ParkingSpot.REGULAR
    elif choice == "2":
        spot_type = ParkingSpot.HANDICAPPED
    elif choice == "3":
        spot_type = ParkingSpot.EV
    else:
        print("Invalid spot type.")
        return

    try:

        hourly_rate = float(input("Hourly Rate: "))

        if spot_type == ParkingSpot.EV:
            kwh_rate = float(input("kWh Rate: "))
        else:
            kwh_rate = 0.0

        manager.add_spot(
            spot_id,
            lot_id,
            spot_type,
            hourly_rate,
            kwh_rate
        )

        print("\nParking spot added successfully!")

    except Exception as e:
        print(f"\nError: {e}")


def register_vehicle(manager):

    print("\n===== Register Vehicle =====")

    license_plate = input("License Plate: ").strip()
    owner_name = input("Owner Name: ").strip()

    print("\nVehicle Types")
    print("1. Car")
    print("2. Motorcycle")
    print("3. EV Car")

    choice = input("Select vehicle type: ").strip()

    if choice == "1":
        vehicle_type = Vehicle.CAR
    elif choice == "2":
        vehicle_type = Vehicle.MOTORCYCLE
    elif choice == "3":
        vehicle_type = Vehicle.EV_CAR
    else:
        print("Invalid vehicle type.")
        return

    try:

        manager.register_vehicle(
            license_plate,
            owner_name,
            vehicle_type
        )

        print("\nVehicle registered successfully!")

    except Exception as e:

        print(f"\nError: {e}")

def check_in_vehicle(manager):

    print("\n===== Check In Vehicle =====")

    license_plate = input("License Plate: ").strip()

    lot_id = input("Preferred Lot ID: ").strip()

    try:

        session = manager.check_in_vehicle(
            license_plate,
            lot_id
        )

        print("\nVehicle checked in successfully!")

        print(f"Session ID : {session.session_id}")
        print(f"Spot ID    : {session.spot_id}")
        print(f"Lot ID     : {session.lot_id}")
        print(f"Check In   : {session.check_in_time}")

    except Exception as e:

        print(f"\nError: {e}")

def check_out_vehicle(manager):

    print("\n===== Check Out Vehicle =====")

    session_id = input("Session ID: ").strip()

    try:

        session = manager.check_out_vehicle(session_id)

        print("\nVehicle checked out successfully!")

        print(f"Session ID   : {session.session_id}")
        print(f"Vehicle      : {session.license_plate}")
        print(f"Spot         : {session.spot_id}")
        print(f"Check Out    : {session.check_out_time}")
        print(f"Parking Fee  : Rs. {session.parking_fee:.2f}")

    except Exception as e:

        print(f"\nError: {e}")   

def start_charging_session(manager):

    print("\n===== Start Charging Session =====")

    parking_session_id = input(
        "Parking Session ID: "
    ).strip()

    try:

        start_meter = float(
            input("Current Meter Reading (kWh): ")
        )

        charging_session = manager.start_charging_session(
            parking_session_id,
            start_meter
        )

        print("\nCharging session started successfully!")

        print(
            f"Charging Session ID : "
            f"{charging_session.charging_session_id}"
        )

        print(
            f"Parking Session ID  : "
            f"{charging_session.parking_session_id}"
        )

        print(
            f"Start Time          : "
            f"{charging_session.start_time}"
        )

        print(
            f"Start Meter         : "
            f"{charging_session.start_meter} kWh"
        )

    except Exception as e:

        print(f"\nError: {e}")         

def stop_charging_session(manager):

    print("\n===== Stop Charging Session =====")

    charging_session_id = input(
        "Charging Session ID: "
    ).strip()

    try:

        end_meter = float(
            input("Ending Meter Reading (kWh): ")
        )

        charging_session = manager.stop_charging_session(
            charging_session_id,
            end_meter
        )

        print("\nCharging session completed successfully!")

        print(
            f"Charging Session ID : "
            f"{charging_session.charging_session_id}"
        )

        print(
            f"Parking Session ID  : "
            f"{charging_session.parking_session_id}"
        )

        print(
            f"End Time            : "
            f"{charging_session.end_time}"
        )

        print(
            f"Energy Used         : "
            f"{charging_session.energy_used():.2f} kWh"
        )

        print(
            f"Charging Cost       : "
            f"Rs. {charging_session.energy_cost:.2f}"
        )

    except Exception as e:

        print(f"\nError: {e}")      

def vehicle_status(manager):

    print("\n===== Vehicle Status =====")

    license_plate = input(
        "License Plate: "
    ).strip()

    try:

        status = manager.get_vehicle_status(
            license_plate
        )

        vehicle = status["vehicle"]

        print("\n========== Vehicle ==========")

        print(f"License Plate : {vehicle.license_plate}")
        print(f"Owner         : {vehicle.owner_name}")
        print(f"Type          : {vehicle.vehicle_type}")

        if status["active_session"] is None:

            print("\nStatus : Not Parked")

        else:

            session = status["active_session"]

            print("\nStatus : Currently Parked")

            print(f"Session ID : {session.session_id}")
            print(f"Lot ID     : {session.lot_id}")
            print(f"Spot ID    : {session.spot_id}")
            print(f"Check In   : {session.check_in_time}")

    except Exception as e:

        print(f"\nError: {e}")              

def active_sessions(manager):

    print("\n===== Active Parking Sessions =====")

    try:

        sessions = manager.get_active_sessions()

        if not sessions:

            print("\nNo active sessions found.")
            return

        print()

        for session in sessions:

            print("=" * 50)

            print(f"Session ID : {session.session_id}")
            print(f"Vehicle    : {session.license_plate}")
            print(f"Lot ID     : {session.lot_id}")
            print(f"Spot ID    : {session.spot_id}")
            print(f"Check In   : {session.check_in_time}")
            print(f"Status     : {session.status}")

        print("=" * 50)

    except Exception as e:

        print(f"\nError: {e}")

def vehicle_history(manager):

    print("\n===== Vehicle History =====")

    license_plate = input(
        "License Plate: "
    ).strip()

    try:

        history = manager.get_vehicle_history(
            license_plate
        )

        if not history:

            print("\nNo parking history found.")
            return

        print()

        for session in history:

            print("=" * 55)

            print(f"Session ID   : {session.session_id}")
            print(f"Lot ID       : {session.lot_id}")
            print(f"Spot ID      : {session.spot_id}")
            print(f"Check In     : {session.check_in_time}")
            print(f"Check Out    : {session.check_out_time}")
            print(f"Parking Fee  : Rs. {session.parking_fee:.2f}")
            print(f"Status       : {session.status}")

        print("=" * 55)

    except Exception as e:

        print(f"\nError: {e}")        

def generate_report(manager):

    print("\n===== Generate Facility Report =====")

    try:

        report = manager.generate_report()

        print("\nFacility report generated successfully!")

        print("\n========== Summary ==========")

        print(f"Total Lots               : {report['total_lots']}")
        print(f"Total Spots              : {report['total_spots']}")

        print(
            f"Parking Revenue          : "
            f"Rs. {report['parking_revenue']:.2f}"
        )

        print(
            f"Charging Revenue         : "
            f"Rs. {report['charging_revenue']:.2f}"
        )

        print(
            f"Active Parking Sessions  : "
            f"{report['active_sessions']}"
        )

        print(
            f"Active Charging Sessions : "
            f"{report['active_charging_sessions']}"
        )

        print(
            f"Report Generated At      : "
            f"{report['generated_at']}"
        )

        print("\nReport saved as:")
        print("facility_report.txt")

    except Exception as e:

        print(f"\nError: {e}")        

def main():

    manager = FacilityManager()

    while True:

        print_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_parking_lot(manager)

        elif choice == "2":
            view_parking_lots(manager)

        elif choice == "3":
            add_parking_spot(manager)

        elif choice == "4":
            register_vehicle(manager)

        elif choice == "5":
            check_in_vehicle(manager)

        elif choice == "6":
            check_out_vehicle(manager)

        elif choice == "7":
            start_charging_session(manager)

        elif choice == "8":
            stop_charging_session(manager)

        elif choice == "9":
            vehicle_status(manager)

        elif choice == "10":
            active_sessions(manager)

        elif choice == "11":
            vehicle_history(manager)

        elif choice == "12":
            generate_report(manager)

        elif choice == "13":
            print("\nThank you for using Smart Parking System.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()