"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_group

InventoryGroupList: TypeAlias = list["capo_ssm.types.inventory_group.InventoryGroup"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryGroupList) -> list:
    import capo_ssm.types.inventory_group

    out: list = []
    for item in value:
        out.append(capo_ssm.types.inventory_group._serialize_aws_json_1_1(item))
    return out
