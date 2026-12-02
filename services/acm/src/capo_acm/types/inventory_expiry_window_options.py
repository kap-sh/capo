"""Generated from Smithy shape ``com.amazonaws.acm#InventoryExpiryWindowOptions``."""

from typing_extensions import TypedDict


class InventoryExpiryWindowOptions(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryExpiryWindowOptions) -> dict:
    out: dict = {}
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryExpiryWindowOptions:
    out: InventoryExpiryWindowOptions = {}  # type: ignore[typeddict-item]
    return out
