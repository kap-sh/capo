"""Generated from Smithy shape ``com.amazonaws.lightsail#PartnerStatus``."""

from typing import Literal, TypeAlias, cast

PartnerStatus: TypeAlias = Literal[
    "Active",
    "Suspended",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> PartnerStatus:
    return cast(PartnerStatus, data)
