"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregate``."""

from typing import Literal, TypeAlias, cast

"""The aggregates GetInventoryInsights can return. Values can be added; clients must accept values they do not know."""
InventoryAggregate: TypeAlias = Literal[
    "EXPIRY_WINDOW",
    "ISSUANCE_TYPE",
    "REGION",
    "IN_USE",
    "KEY_ALGORITHM",
    "HIGHEST_FINDING_SEVERITY",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAggregate) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryAggregate:
    return cast(InventoryAggregate, data)
