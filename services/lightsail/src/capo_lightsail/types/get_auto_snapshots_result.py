"""Generated from Smithy shape ``com.amazonaws.lightsail#GetAutoSnapshotsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.auto_snapshot_details_list
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type


class GetAutoSnapshotsResult(TypedDict, closed=True):
    resource_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the source instance or disk for the automatic snapshots.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The resource type of the automatic snapshot. The possible values are <code>Instance</code>, and <code>Disk</code>.</p>"""
    auto_snapshots: NotRequired[
        "capo_lightsail.types.auto_snapshot_details_list.AutoSnapshotDetailsList"
    ]
    """<p>An array of objects that describe the automatic snapshots that are available for the specified source instance or disk.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAutoSnapshotsResult:
    out: GetAutoSnapshotsResult = {}  # type: ignore[typeddict-item]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("autoSnapshots") is not None:
        import capo_lightsail.types.auto_snapshot_details_list

        out["auto_snapshots"] = (
            capo_lightsail.types.auto_snapshot_details_list._deserialize_aws_json_1_1(
                data["autoSnapshots"]
            )
        )
    return out
