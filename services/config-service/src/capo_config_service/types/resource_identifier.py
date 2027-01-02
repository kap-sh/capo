"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.resource_deletion_time
    import capo_config_service.types.resource_id
    import capo_config_service.types.resource_name
    import capo_config_service.types.resource_type


class ResourceIdentifier(TypedDict, closed=True):
    resource_type: NotRequired["capo_config_service.types.resource_type.ResourceType"]
    """<p>The type of resource.</p>"""
    resource_id: NotRequired["capo_config_service.types.resource_id.ResourceId"]
    """<p>The ID of the resource (for example, <code>sg-xxxxxx</code>).</p>"""
    resource_name: NotRequired["capo_config_service.types.resource_name.ResourceName"]
    """<p>The custom name of the resource (if available).</p>"""
    resource_deletion_time: NotRequired[
        "capo_config_service.types.resource_deletion_time.ResourceDeletionTime"
    ]
    """<p>The time that the resource was deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceIdentifier:
    out: ResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        import capo_config_service.types.resource_type

        out["resource_type"] = (
            capo_config_service.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    if data.get("resourceDeletionTime") is not None:
        import capo_config_service.types.resource_deletion_time

        out["resource_deletion_time"] = (
            capo_config_service.types.resource_deletion_time._deserialize_aws_json_1_1(
                data["resourceDeletionTime"]
            )
        )
    return out
