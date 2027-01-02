"""Generated from Smithy shape ``com.amazonaws.licensemanager#ListResourceInventoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.resource_inventory_list
    import capo_license_manager.types.string


class ListResourceInventoryResponse(TypedDict, closed=True):
    resource_inventory_list: NotRequired[
        "capo_license_manager.types.resource_inventory_list.ResourceInventoryList"
    ]
    """<p>Information about the resources.</p>"""
    next_token: NotRequired["capo_license_manager.types.string.String"]
    """<p>Token for the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListResourceInventoryResponse:
    out: ListResourceInventoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceInventoryList") is not None:
        import capo_license_manager.types.resource_inventory_list

        out["resource_inventory_list"] = (
            capo_license_manager.types.resource_inventory_list._deserialize_aws_json_1_1(
                data["ResourceInventoryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
