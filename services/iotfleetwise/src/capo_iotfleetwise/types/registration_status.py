"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#RegistrationStatus``."""

from typing import Literal, TypeAlias, cast

RegistrationStatus: TypeAlias = Literal[
    "REGISTRATION_PENDING",
    "REGISTRATION_SUCCESS",
    "REGISTRATION_FAILURE",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> RegistrationStatus:
    return cast(RegistrationStatus, data)
