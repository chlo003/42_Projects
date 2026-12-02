from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class Rank_Enum(Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember_Model(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank_Enum
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission_Model(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember_Model] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_Validation_Rules(self) -> "SpaceMission_Model":
        if not self.mission_id.startswith("M"):
            raise ValueError('Mission ID must start with "M"')
        if not any(member.rank.name == "captain" or
                   member.rank.name == "commander" for member in self.crew):
            raise ValueError("Mission must have at least "
                             "one Commander or Captain")
        has_experience = (sum([1 for member in self.crew
                               if member.years_experience >= 5])
                          / len(self.crew)) * 100
        if self.duration_days > 365 and not (has_experience >= 50):
            raise ValueError("Long missions (> 365 days) need "
                             "50% experienced crew (5+ years)")
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main() -> None:

    crew = [{
        "member_id": "M_SC",
        "name": "Sarah Connor",
        "rank": "commander",
        "age": "35",
        "specialization": "Mission Command",
        "years_experience": "8",
        "is_active": True
    }, {
        "member_id": "M_JS",
        "name": "John Smith",
        "rank": "lieutenant",
        "age": "33",
        "specialization": "Navigation",
        "years_experience": "6",
        "is_active": True
    }, {
        "member_id": "M_AJ",
        "name": "Alice Johnson",
        "rank": "officer",
        "age": "30",
        "specialization": "Engineering",
        "years_experience": "4",
        "is_active": True
    }]

    mission = {
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": datetime.now(),
        "duration_days": 900,
        "crew": crew,
        "mission_status": "planned",
        "budget_millions": 2500.0
    }

    print("Space Mission Crew Validation")

    for _ in range(2):
        print("=========================================")
        try:
            chosen_mission = SpaceMission_Model.model_validate(mission)
            print("Valid mission created:")
            print(f"Mission: {chosen_mission.mission_name}")
            print(f"ID: {chosen_mission.mission_id}")
            print(f"Destination: {chosen_mission.destination}")
            print(f"Duration: {chosen_mission.duration_days} days")
            print(f"Budget: ${chosen_mission.budget_millions}M")
            print(f"Crew size: {len(chosen_mission.crew)}")
            print("Crew members:")
            for member in chosen_mission.crew:
                print(f"- {member.name} ({member.rank.name})"
                      f" - {member.specialization}")
            print()

        except ValidationError as e:
            print("Expected validation error:")
            print(e.errors()[0]["msg"])

        crew[0]["rank"] = "cadet"


if __name__ == "__main__":
    main()
