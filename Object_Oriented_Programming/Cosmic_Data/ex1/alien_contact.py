from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class ContactType_Enum(Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact_Model(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType_Enum
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def custom_Validation_Rules(self) -> "AlienContact_Model":
        if not self.contact_id.startswith("AC"):
            raise ValueError('Contact ID must start with "AC"')
        if self.contact_type.name == "physical" and not self.is_verified:
            raise ValueError('Physical contact reports must be verified')
        if self.contact_type.name == "telepathic" and self.witness_count < 3:
            raise ValueError('Telepathic contact requires at'
                             ' least 3 witnesses')
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError('Strong signals (>7.0) must include a'
                             ' received message')
        return self


def main() -> None:

    alien_contact_log = {
        "contact_id": "AC_2024_001",
        "timestamp": datetime.now(),
        "location": "Area 51, Nevada",
        "contact_type": "radio",
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli",
        "is_verified": False
    }

    print("Alien Contact Log Validation")

    for _ in range(2):
        print("======================================")
        try:
            log_validation = AlienContact_Model.model_validate(
                alien_contact_log)
            print("Valid contact report:")
            print(f"ID: {log_validation.contact_id}")
            print(f"Type: {log_validation.contact_type}")
            print(f"Location: {log_validation.location}")
            print(f"Signal: {log_validation.signal_strength}/10")
            print(f"Duration: {log_validation.duration_minutes} minutes")
            print(f"Witnesses: {log_validation.witness_count}")
            print(f"Message: '{log_validation.message_received}'")
            print()

        except ValidationError as e:
            print("Expected validation error:")
            print(e.errors()[0]["msg"])

        alien_contact_log["contact_type"] = "telepathic"
        alien_contact_log["witness_count"] = 2


if __name__ == "__main__":
    main()
