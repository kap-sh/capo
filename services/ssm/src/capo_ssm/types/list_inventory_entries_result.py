"""Generated from Smithy shape ``com.amazonaws.ssm#ListInventoryEntriesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.instance_id
    import capo_ssm.types.inventory_item_capture_time
    import capo_ssm.types.inventory_item_entry_list
    import capo_ssm.types.inventory_item_schema_version
    import capo_ssm.types.inventory_item_type_name
    import capo_ssm.types.next_token


class ListInventoryEntriesResult(TypedDict, closed=True):
    type_name: NotRequired[
        "capo_ssm.types.inventory_item_type_name.InventoryItemTypeName"
    ]
    """<p>The type of inventory item returned by the request.</p>"""
    instance_id: NotRequired["capo_ssm.types.instance_id.InstanceId"]
    """<p>The managed node ID targeted by the request to query inventory information.</p>"""
    schema_version: NotRequired[
        "capo_ssm.types.inventory_item_schema_version.InventoryItemSchemaVersion"
    ]
    """<p>The inventory schema version used by the managed nodes.</p>"""
    capture_time: NotRequired[
        "capo_ssm.types.inventory_item_capture_time.InventoryItemCaptureTime"
    ]
    """<p>The time that inventory information was collected for the managed nodes.</p>"""
    entries: NotRequired[
        "capo_ssm.types.inventory_item_entry_list.InventoryItemEntryList"
    ]
    """<p>A list of inventory items on the managed nodes.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token to use when requesting the next set of items. If there are no additional items to return, the string is empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInventoryEntriesResult:
    out: ListInventoryEntriesResult = {}  # type: ignore[typeddict-item]
    if data.get("TypeName") is not None:
        out["type_name"] = data["TypeName"]
    if data.get("InstanceId") is not None:
        out["instance_id"] = data["InstanceId"]
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    if data.get("CaptureTime") is not None:
        out["capture_time"] = data["CaptureTime"]
    if data.get("Entries") is not None:
        import capo_ssm.types.inventory_item_entry_list

        out["entries"] = (
            capo_ssm.types.inventory_item_entry_list._deserialize_aws_json_1_1(
                data["Entries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
