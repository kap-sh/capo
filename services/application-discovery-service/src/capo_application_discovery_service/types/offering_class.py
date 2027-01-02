"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#OfferingClass``."""

from typing import Literal, TypeAlias

OfferingClass: TypeAlias = Literal[
    "STANDARD",
    "CONVERTIBLE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OfferingClass) -> str:
    return value
