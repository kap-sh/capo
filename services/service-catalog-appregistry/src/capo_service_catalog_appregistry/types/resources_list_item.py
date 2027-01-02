"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ResourcesListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.arn
    import capo_service_catalog_appregistry.types.resource_item_type
    import capo_service_catalog_appregistry.types.resources_list_item_error_message
    import capo_service_catalog_appregistry.types.string


class ResourcesListItem(TypedDict, closed=True):
    resource_arn: NotRequired["capo_service_catalog_appregistry.types.arn.Arn"]
    """<p> The Amazon resource name (ARN) of the resource. </p>"""
    error_message: NotRequired[
        "capo_service_catalog_appregistry.types.resources_list_item_error_message.ResourcesListItemErrorMessage"
    ]
    """<p> The message returned if the call fails. </p>"""
    status: NotRequired["capo_service_catalog_appregistry.types.string.String"]
    """<p> The status of the list item. </p>"""
    resource_type: NotRequired[
        "capo_service_catalog_appregistry.types.resource_item_type.ResourceItemType"
    ]
    """<p> Provides information about the AppRegistry resource type. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourcesListItem:
    out: ResourcesListItem = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out
