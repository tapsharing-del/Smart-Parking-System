from flask import Flask, request, jsonify

from facility_manager import FacilityManager

app = Flask(__name__)

manager = FacilityManager()

def error_response(message, status):

    return jsonify({

        "success": False,

        "error": message

    }), status

@app.get("/")
def home():

    return {
        "project": "Smart Parking System",
        "status": "API Running",
        "version": "1.0"
    }


@app.post("/lots")
def create_lot():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    required = [
        "lot_id",
        "name",
        "location"
    ]

    missing = []

    for field in required:

        if field not in data:
            missing.append(field)

    if missing:

        return jsonify({
            "error": "Missing required fields.",
            "missing": missing
        }), 400

    try:

        manager.add_lot(
            data["lot_id"],
            data["name"],
            data["location"]
        )

        return jsonify({

            "message": "Parking lot created successfully.",

            "lot": {

                "lot_id": data["lot_id"],
                "name": data["name"],
                "location": data["location"]

            }

        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400


@app.get("/lots")
def get_lots():

    try:

        lots = []

        for lot in manager.lots.values():

            total_spots = len(lot.spot_ids)

            available = 0
            occupied = 0
            out_of_service = 0

            for spot_id in lot.spot_ids:

                if spot_id not in manager.spots:
                    continue

                spot = manager.spots[spot_id]

                if spot.status == "AVAILABLE":
                    available += 1

                elif spot.status == "OCCUPIED":
                    occupied += 1

                elif spot.status == "OUT_OF_SERVICE":
                    out_of_service += 1

            lots.append({

                "lot_id": lot.lot_id,
                "name": lot.name,
                "location": lot.location,

                "summary": {

                    "total_spots": total_spots,
                    "available": available,
                    "occupied": occupied,
                    "out_of_service": out_of_service

                }

            })

        return jsonify(lots), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


@app.post("/lots/<lot_id>/spots")
def create_spot(lot_id):

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    required = [
        "spot_id",
        "spot_type",
        "hourly_rate"
    ]

    missing = []

    for field in required:

        if field not in data:
            missing.append(field)

    if missing:

        return jsonify({
            "error": "Missing required fields.",
            "missing": missing
        }), 400

    try:

        kwh_rate = data.get("kwh_rate", 0)

        manager.add_spot(
            data["spot_id"],
            lot_id,
            data["spot_type"],
            data["hourly_rate"],
            kwh_rate
        )

        return jsonify({

            "message": "Parking spot created successfully.",

            "spot": {

                "spot_id": data["spot_id"],
                "lot_id": lot_id,
                "spot_type": data["spot_type"],
                "hourly_rate": data["hourly_rate"],
                "kwh_rate": kwh_rate

            }

        }), 201

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 400

@app.get("/spots/<spot_id>")
def get_spot(spot_id):

    try:

        if spot_id not in manager.spots:

            return jsonify({
                "error": "Spot not found."
            }), 404

        spot = manager.spots[spot_id]

        return jsonify({

            "spot_id": spot.spot_id,
            "lot_id": spot.lot_id,
            "spot_type": spot.spot_type,
            "status": spot.status,
            "hourly_rate": spot.hourly_rate,
            "kwh_rate": spot.kwh_rate

        }), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

@app.patch("/spots/<spot_id>")
def update_spot(spot_id):

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    try:

        if spot_id not in manager.spots:

            return jsonify({
                "error": "Spot not found."
            }), 404

        spot = manager.spots[spot_id]

        if "status" in data:
            spot.status = data["status"]

        if "hourly_rate" in data:
            spot.hourly_rate = data["hourly_rate"]

        if "kwh_rate" in data:
            spot.kwh_rate = data["kwh_rate"]

        manager.save_spots()

        return jsonify({

            "message": "Spot updated successfully.",

            "spot": {

                "spot_id": spot.spot_id,
                "lot_id": spot.lot_id,
                "spot_type": spot.spot_type,
                "status": spot.status,
                "hourly_rate": spot.hourly_rate,
                "kwh_rate": spot.kwh_rate

            }

        }), 200

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

@app.delete("/spots/<spot_id>")
def delete_spot(spot_id):

    try:

        if spot_id not in manager.spots:

            return jsonify({
                "error": "Spot not found."
            }), 404

        spot = manager.spots[spot_id]

        if spot.status == "OCCUPIED":

            return jsonify({
                "error": "Cannot delete an occupied spot."
            }), 409

        if spot.lot_id in manager.lots:

            lot = manager.lots[spot.lot_id]

            if spot_id in lot.spot_ids:

                lot.spot_ids.remove(spot_id)

        del manager.spots[spot_id]

        manager.save_lots()
        manager.save_spots()

        return jsonify({

            "message": "Parking spot deleted successfully."

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500

@app.post("/vehicles")
def register_vehicle():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    required = [
        "license_plate",
        "owner_name",
        "vehicle_type"
    ]

    missing = []

    for field in required:

        if field not in data:
            missing.append(field)

    if missing:

        return jsonify({
            "error": "Missing required fields.",
            "missing": missing
        }), 400

    try:

        manager.register_vehicle(

            data["license_plate"],
            data["owner_name"],
            data["vehicle_type"]

        )

        return jsonify({

            "message": "Vehicle registered successfully.",

            "vehicle": {

                "license_plate": data["license_plate"],
                "owner_name": data["owner_name"],
                "vehicle_type": data["vehicle_type"]

            }

        }), 201

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400    

@app.post("/sessions/check-in")
def check_in_vehicle():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    required = [
        "license_plate",
        "lot_id"
    ]

    missing = []

    for field in required:

        if field not in data:
            missing.append(field)

    if missing:

        return jsonify({
            "error": "Missing required fields.",
            "missing": missing
        }), 400

    try:

        session = manager.check_in_vehicle(
            data["license_plate"],
            data["lot_id"]
        )

        return jsonify({

            "message": "Vehicle checked in successfully.",

            "session": {

                "session_id": session.session_id,
                "license_plate": session.license_plate,
                "spot_id": session.spot_id,
                "lot_id": session.lot_id,
                "check_in_time": session.check_in_time,
                "status": session.status

            }

        }), 201

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400

@app.post("/sessions/<session_id>/check-out")
def check_out_vehicle(session_id):

    try:

        session = manager.check_out_vehicle(session_id)

        return jsonify({

            "message": "Vehicle checked out successfully.",

            "session": {

                "session_id": session.session_id,
                "license_plate": session.license_plate,
                "spot_id": session.spot_id,
                "lot_id": session.lot_id,
                "check_in_time": session.check_in_time,
                "check_out_time": session.check_out_time,
                "parking_fee": session.parking_fee,
                "status": session.status

            }

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400

@app.post("/sessions/<session_id>/charging/start")
def start_charging(session_id):

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    if "start_meter" not in data:

        return jsonify({
            "error": "start_meter is required."
        }), 400

    try:

        charging_session = manager.start_charging_session(
            session_id,
            data["start_meter"]
        )

        return jsonify({

            "message": "Charging session started successfully.",

            "charging_session": {

                "charging_session_id": charging_session.charging_session_id,
                "parking_session_id": charging_session.parking_session_id,
                "start_time": charging_session.start_time,
                "start_meter": charging_session.start_meter,
                "status": charging_session.status

            }

        }), 201

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400    

@app.post("/sessions/<session_id>/charging/stop")
def stop_charging(session_id):

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required."
        }), 400

    if "end_meter" not in data:

        return jsonify({
            "error": "end_meter is required."
        }), 400

    try:

        charging_session = manager.stop_charging_session(
            session_id,
            data["end_meter"]
        )

        return jsonify({

            "message": "Charging session stopped successfully.",

            "charging_session": {

                "charging_session_id":
                    charging_session.charging_session_id,

                "parking_session_id":
                    charging_session.parking_session_id,

                "start_time":
                    charging_session.start_time,

                "end_time":
                    charging_session.end_time,

                "start_meter":
                    charging_session.start_meter,

                "end_meter":
                    charging_session.end_meter,

                "energy_cost":
                    charging_session.energy_cost,

                "status":
                    charging_session.status

            }

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 400

@app.get("/sessions/active")
def active_sessions():

    try:

        sessions = manager.get_active_sessions()

        result = []

        for session in sessions:

            result.append({

                "session_id": session.session_id,
                "license_plate": session.license_plate,
                "lot_id": session.lot_id,
                "spot_id": session.spot_id,
                "check_in_time": session.check_in_time,
                "status": session.status

            })

        return jsonify({

            "total_active_sessions": len(result),
            "sessions": result

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500

@app.get("/vehicles/<license_plate>/status")
def vehicle_status(license_plate):

    try:

        status = manager.get_vehicle_status(
            license_plate
        )

        vehicle = status["vehicle"]
        session = status["active_session"]

        response = {

            "vehicle": {

                "license_plate": vehicle.license_plate,
                "owner_name": vehicle.owner_name,
                "vehicle_type": vehicle.vehicle_type

            },

            "parked": session is not None

        }

        if session:

            response["active_session"] = {

                "session_id": session.session_id,
                "lot_id": session.lot_id,
                "spot_id": session.spot_id,
                "check_in_time": session.check_in_time,
                "status": session.status

            }

        return jsonify(response), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 404

@app.get("/vehicles/<license_plate>/history")
def vehicle_history(license_plate):

    try:

        sessions = manager.get_vehicle_history(
            license_plate
        )

        history = []

        for session in sessions:

            history.append({

                "session_id": session.session_id,
                "lot_id": session.lot_id,
                "spot_id": session.spot_id,
                "check_in_time": session.check_in_time,
                "check_out_time": session.check_out_time,
                "parking_fee": session.parking_fee,
                "status": session.status

            })

        return jsonify({

            "license_plate": license_plate,
            "total_sessions": len(history),
            "history": history

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 404

@app.get("/report")
def generate_report():

    try:

        report = manager.generate_report()

        return jsonify({

            "message": "Facility report generated successfully.",

            "report": report

        }), 200

    except Exception as e:

        return jsonify({

            "error": str(e)

        }), 500                    



if __name__ == "__main__":
    app.run(debug=True)

