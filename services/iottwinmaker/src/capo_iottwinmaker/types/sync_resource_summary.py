"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#SyncResourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.sync_resource_status
    import capo_iottwinmaker.types.sync_resource_type
    import capo_iottwinmaker.types.timestamp


class SyncResourceSummary(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_iottwinmaker.types.sync_resource_type.SyncResourceType"
    ]
    """<p>The resource type.</p>"""
    external_id: NotRequired["capo_iottwinmaker.types.id.Id"]
    """<p>The external ID.</p>"""
    resource_id: NotRequired["capo_iottwinmaker.types.id.Id"]
    """<p>The resource ID.</p>"""
    status: NotRequired[
        "capo_iottwinmaker.types.sync_resource_status.SyncResourceStatus"
    ]
    """<p>The sync resource summary status.</p>"""
    update_date_time: NotRequired["capo_iottwinmaker.types.timestamp.Timestamp"]
    """<p>The update date and time.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SyncResourceSummary:
    out: SyncResourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("externalId") is not None:
        out["external_id"] = data["externalId"]
    if data.get("resourceId") is not None:
        out["resource_id"] = data["resourceId"]
    if data.get("status") is not None:
        import capo_iottwinmaker.types.sync_resource_status

        out["status"] = capo_iottwinmaker.types.sync_resource_status._deserialize_json(
            data["status"]
        )
    if data.get("updateDateTime") is not None:
        import capo_iottwinmaker.types.timestamp

        out["update_date_time"] = capo_iottwinmaker.types.timestamp._deserialize_json(
            data["updateDateTime"]
        )
    return out
