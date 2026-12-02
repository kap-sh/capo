"""Generated from Smithy shape ``com.amazonaws.acm#InventorySortOrder``."""

from typing import Literal, TypeAlias, cast

"""The direction search results are sorted in. Values can be added; clients must accept values they do not know."""
InventorySortOrder: TypeAlias = Literal[
    "ASCENDING",
    "DESCENDING",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventorySortOrder) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventorySortOrder:
    return cast(InventorySortOrder, data)
