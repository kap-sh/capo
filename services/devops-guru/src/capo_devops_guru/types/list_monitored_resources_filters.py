"""Generated from Smithy shape ``com.amazonaws.devopsguru#ListMonitoredResourcesFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.resource_permission
    import capo_devops_guru.types.resource_type_filters


class ListMonitoredResourcesFilters(TypedDict, closed=True):
    resource_permission: "capo_devops_guru.types.resource_permission.ResourcePermission"
    """<p> The permission status of a resource. </p>"""
    resource_type_filters: (
        "capo_devops_guru.types.resource_type_filters.ResourceTypeFilters"
    )
    """<p> The type of resource that you wish to retrieve, such as log groups. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListMonitoredResourcesFilters) -> dict:
    out: dict = {}
    import capo_devops_guru.types.resource_permission

    out["ResourcePermission"] = (
        capo_devops_guru.types.resource_permission._serialize_json(
            value["resource_permission"]
        )
    )
    import capo_devops_guru.types.resource_type_filters

    out["ResourceTypeFilters"] = (
        capo_devops_guru.types.resource_type_filters._serialize_json(
            value["resource_type_filters"]
        )
    )
    return out
