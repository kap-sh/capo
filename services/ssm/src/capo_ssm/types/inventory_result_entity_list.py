"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryResultEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.inventory_result_entity

InventoryResultEntityList: TypeAlias = list[
    "capo_ssm.types.inventory_result_entity.InventoryResultEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InventoryResultEntityList:
    import capo_ssm.types.inventory_result_entity

    out: InventoryResultEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.inventory_result_entity._deserialize_aws_json_1_1(item)
        )
    return out
