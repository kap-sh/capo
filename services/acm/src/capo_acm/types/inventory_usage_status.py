"""Generated from Smithy shape ``com.amazonaws.acm#InventoryUsageStatus``."""

from typing import Literal, TypeAlias

"""Whether a certificate was observed in use, as counted when it was last collected. Values can be added; clients must accept values they do not know."""
InventoryUsageStatus: TypeAlias = Literal[
    "IN_USE",
    "NOT_IN_USE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryUsageStatus) -> str:
    return value
