"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAssociationStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether an ACM certificate still holds a certificate. Values can be added; clients must accept values they do not know."""
InventoryAssociationStatus: TypeAlias = Literal[
    "CURRENT",
    "REPLACED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAssociationStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryAssociationStatus:
    return cast(InventoryAssociationStatus, data)
