"""Generated from Smithy shape ``com.amazonaws.acm#InventoryFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.inventory_finding

InventoryFindingList: TypeAlias = list[
    "capo_acm.types.inventory_finding.InventoryFinding"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryFindingList) -> list:
    import capo_acm.types.inventory_finding

    out: list = []
    for item in value:
        out.append(capo_acm.types.inventory_finding.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> InventoryFindingList:
    import capo_acm.types.inventory_finding

    out: InventoryFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.inventory_finding.deserialize_aws_json_1_1(item))
    return out
