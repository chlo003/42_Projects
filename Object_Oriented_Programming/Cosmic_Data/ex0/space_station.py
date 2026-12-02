from pydantic import BaseModel, Field, ValidationError
from datetime import datetime


class SpaceStation_Model(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:

    starlight_beacon = {
        "station_id": "ISS001",
        "name": "starlight_beacon",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": datetime.now(),
        "is_operational": True,
        "notes": None
    }
    print("Space Station Data Validation")

    for _ in range(2):
        print("========================================")
        try:
            death_star = SpaceStation_Model.model_validate(starlight_beacon)
            print("Valid station created:")
            print(f"ID: {death_star.station_id}")
            print(f"Name: {death_star.name}")
            print(f"Crew: {death_star.crew_size} people")
            print(f"Power: {death_star.power_level}%")
            print(f"Oxygen: {death_star.oxygen_level}%")
            if death_star.is_operational is True:
                print("Status: Operational")
            else:
                print("Status: Not Operational")
            print()
        except ValidationError as e:
            print("Expected validation error:")
            print(e.errors()[0]["msg"])

        starlight_beacon["crew_size"] = 26


if __name__ == "__main__":
    main()
