"""Generated from Smithy shape ``com.amazonaws.acm#InventoryTier``."""

from typing import Literal, TypeAlias, cast

"""An AWS Certificate Manager (ACM) plan. This API calls the ACM plan the inventory tier. An organization with no ACM plan has no InventoryTierConfiguration. Values can be added; clients must accept values they do not know."""
InventoryTier: TypeAlias = Literal[
    "ESSENTIALS",
    "PRO",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryTier) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InventoryTier:
    return cast(InventoryTier, data)
