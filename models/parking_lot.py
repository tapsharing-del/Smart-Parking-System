"""
Parking Lot Model
"""


class ParkingLot:

    def __init__(
        self,
        lot_id,
        name,
        location,
        spot_ids=None
    ):

        self.lot_id = lot_id
        self.name = name
        self.location = location
        self.spot_ids = spot_ids if spot_ids is not None else []

    def add_spot(self, spot_id):

        if spot_id not in self.spot_ids:
            self.spot_ids.append(spot_id)

    def remove_spot(self, spot_id):

        if spot_id in self.spot_ids:
            self.spot_ids.remove(spot_id)

    def to_dict(self):

        return {
            "lot_id": self.lot_id,
            "name": self.name,
            "location": self.location,
            "spot_ids": self.spot_ids
        }

    @classmethod
    def from_dict(cls, data):

        return cls(
            lot_id=data["lot_id"],
            name=data["name"],
            location=data["location"],
            spot_ids=data.get("spot_ids", [])
        )

    def __str__(self):

        return (
            f"ParkingLot("
            f"ID={self.lot_id}, "
            f"Name={self.name}, "
            f"Location={self.location}, "
            f"Total Spots={len(self.spot_ids)}"
            f")"
        )