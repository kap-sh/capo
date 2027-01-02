"""Generated from Smithy shape ``com.amazonaws.ssm#InventoryItemAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.inventory_attribute_data_type
    import capo_ssm.types.inventory_item_attribute_name


class InventoryItemAttribute(TypedDict, closed=True):
    name: "capo_ssm.types.inventory_item_attribute_name.InventoryItemAttributeName"
    """<p>Name of the inventory item attribute.</p>"""
    data_type: "capo_ssm.types.inventory_attribute_data_type.InventoryAttributeDataType"
    """<p>The data type of the inventory item attribute. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InventoryItemAttribute:
    out: InventoryItemAttribute = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("DataType") is not None:
        import capo_ssm.types.inventory_attribute_data_type

        out["data_type"] = (
            capo_ssm.types.inventory_attribute_data_type._deserialize_aws_json_1_1(
                data["DataType"]
            )
        )
    else:
        import typing

        out["data_type"] = typing.cast(
            "capo_ssm.types.inventory_attribute_data_type.InventoryAttributeDataType",
            "",
        )
    return out
