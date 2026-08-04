"""
Custom Exceptions for Smart Parking System
"""


class SmartParkingError(Exception):
    """Base exception for the Smart Parking System."""
    pass


# -----------------------------
# Duplicate Resource Errors
# -----------------------------

class DuplicateLotError(SmartParkingError):
    pass


class DuplicateSpotError(SmartParkingError):
    pass


class DuplicateVehicleError(SmartParkingError):
    pass


class DuplicateLicensePlateError(SmartParkingError):
    pass

class NoCompatibleSpotAvailableError(SmartParkingError):
    pass


# -----------------------------
# Resource Not Found
# -----------------------------

class ResourceNotFoundError(SmartParkingError):
    pass


# -----------------------------
# Validation Errors
# -----------------------------

class ValidationError(SmartParkingError):
    pass


# -----------------------------
# Parking Session Errors
# -----------------------------

class VehicleAlreadyCheckedInError(SmartParkingError):
    pass


class NoCompatibleSpotError(SmartParkingError):
    pass


class IncompatibleSpotError(SmartParkingError):
    pass


class ParkingSessionCompletedError(SmartParkingError):
    pass


class SpotOccupiedError(SmartParkingError):
    pass


class SpotDeletionError(SmartParkingError):
    pass


# -----------------------------
# Charging Errors
# -----------------------------

class ChargingNotAllowedError(SmartParkingError):
    pass


class ChargingAlreadyActiveError(SmartParkingError):
    pass


class ChargingNotStartedError(SmartParkingError):
    pass


class ChargingAlreadyCompletedError(SmartParkingError):
    pass


# -----------------------------
# Billing Errors
# -----------------------------

class InvalidRateError(SmartParkingError):
    pass


# -----------------------------
# API Errors
# -----------------------------

class BadRequestError(SmartParkingError):
    pass