"""Generated from Smithy shape ``com.amazonaws.devopsguru#MonitoredResourceIdentifier``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.monitored_resource_name
    import capo_devops_guru.types.resource_collection
    import capo_devops_guru.types.resource_permission
    import capo_devops_guru.types.resource_type
    import capo_devops_guru.types.timestamp


class MonitoredResourceIdentifier(TypedDict, closed=True):
    monitored_resource_name: NotRequired[
        "capo_devops_guru.types.monitored_resource_name.MonitoredResourceName"
    ]
    """<p> The name of the resource being monitored. </p>"""
    type: NotRequired["capo_devops_guru.types.resource_type.ResourceType"]
    """<p> The type of resource being monitored. </p>"""
    resource_permission: NotRequired[
        "capo_devops_guru.types.resource_permission.ResourcePermission"
    ]
    """<p> The permission status of a resource. </p>"""
    last_updated: NotRequired["capo_devops_guru.types.timestamp.Timestamp"]
    """<p> The time at which DevOps Guru last updated this resource. </p>"""
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection.ResourceCollection"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MonitoredResourceIdentifier:
    out: MonitoredResourceIdentifier = {}  # type: ignore[typeddict-item]
    if data.get("MonitoredResourceName") is not None:
        out["monitored_resource_name"] = data["MonitoredResourceName"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("ResourcePermission") is not None:
        import capo_devops_guru.types.resource_permission

        out["resource_permission"] = (
            capo_devops_guru.types.resource_permission._deserialize_json(
                data["ResourcePermission"]
            )
        )
    if data.get("LastUpdated") is not None:
        import capo_devops_guru.types.timestamp

        out["last_updated"] = capo_devops_guru.types.timestamp._deserialize_json(
            data["LastUpdated"]
        )
    if data.get("ResourceCollection") is not None:
        import capo_devops_guru.types.resource_collection

        out["resource_collection"] = (
            capo_devops_guru.types.resource_collection._deserialize_json(
                data["ResourceCollection"]
            )
        )
    return out
