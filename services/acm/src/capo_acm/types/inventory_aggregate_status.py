"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether an aggregate result holds counts. Values can be added; clients must accept values they do not know."""
InventoryAggregateStatus: TypeAlias = Literal[
    "COMPLETE",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> InventoryAggregateStatus:
    return cast(InventoryAggregateStatus, data)
