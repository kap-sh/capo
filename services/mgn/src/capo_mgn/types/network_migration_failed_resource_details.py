"""Generated from Smithy shape ``com.amazonaws.mgn#NetworkMigrationFailedResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.large_bounded_string
    import capo_mgn.types.logical_id
    import capo_mgn.types.network_migration_failed_resource_status


class NetworkMigrationFailedResourceDetails(TypedDict, closed=True):
    logical_id: NotRequired["capo_mgn.types.logical_id.LogicalID"]
    """<p>The logical ID of the failed resource.</p>"""
    status: NotRequired[
        "capo_mgn.types.network_migration_failed_resource_status.NetworkMigrationFailedResourceStatus"
    ]
    """<p>The status of the failed resource.</p>"""
    status_reason: NotRequired["capo_mgn.types.large_bounded_string.LargeBoundedString"]
    """<p>The reason why the resource failed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkMigrationFailedResourceDetails:
    out: NetworkMigrationFailedResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("logicalID") is not None:
        out["logical_id"] = data["logicalID"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
