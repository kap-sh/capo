"""Generated from Smithy shape ``com.amazonaws.acm#InventoryStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether collection is on. Values can be added; clients must accept values they do not know."""
InventoryStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryStatus) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> InventoryStatus:
    return cast(InventoryStatus, data)
