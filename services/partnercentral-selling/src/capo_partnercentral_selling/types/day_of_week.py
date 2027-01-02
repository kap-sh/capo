"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#DayOfWeek``."""

from typing import Literal, TypeAlias, cast

"""Days of the week — universally stable set, modeled as enum per API Design Guide."""
DayOfWeek: TypeAlias = Literal[
    "MONDAY",
    "TUESDAY",
    "WEDNESDAY",
    "THURSDAY",
    "FRIDAY",
    "SATURDAY",
    "SUNDAY",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DayOfWeek) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> DayOfWeek:
    return cast(DayOfWeek, data)
