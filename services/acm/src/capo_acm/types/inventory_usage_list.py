"""Generated from Smithy shape ``com.amazonaws.acm#InventoryUsageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_usage

InventoryUsageList: TypeAlias = list["capo_acm.types.inventory_usage.InventoryUsage"]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryUsageList) -> list:
    import capo_acm.types.inventory_usage

    out: list = []
    for item in value:
        out.append(capo_acm.types.inventory_usage.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryUsageList:
    import capo_acm.types.inventory_usage

    out: InventoryUsageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.inventory_usage.deserialize_aws_json_1_1(item))
    return out
