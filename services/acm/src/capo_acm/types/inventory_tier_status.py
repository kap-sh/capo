"""Generated from Smithy shape ``com.amazonaws.acm#InventoryTierStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether a requested ACM plan is in effect. Values can be added; clients must accept values they do not know."""
InventoryTierStatus: TypeAlias = Literal[
    "PENDING",
    "ACTIVE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryTierStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryTierStatus:
    return cast(InventoryTierStatus, data)
