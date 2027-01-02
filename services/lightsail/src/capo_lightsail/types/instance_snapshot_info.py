"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceSnapshotInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk_info_list
    import capo_lightsail.types.non_empty_string


class InstanceSnapshotInfo(TypedDict, closed=True):
    from_bundle_id: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The bundle ID from which the source instance was created (<code>micro_x_x</code>).</p>"""
    from_blueprint_id: NotRequired[
        "capo_lightsail.types.non_empty_string.NonEmptyString"
    ]
    """<p>The blueprint ID from which the source instance (<code>amazon_linux_2023</code>).</p>"""
    from_disk_info: NotRequired["capo_lightsail.types.disk_info_list.DiskInfoList"]
    """<p>A list of objects describing the disks that were attached to the source instance.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceSnapshotInfo:
    out: InstanceSnapshotInfo = {}  # type: ignore[typeddict-item]
    if data.get("fromBundleId") is not None:
        out["from_bundle_id"] = data["fromBundleId"]
    if data.get("fromBlueprintId") is not None:
        out["from_blueprint_id"] = data["fromBlueprintId"]
    if data.get("fromDiskInfo") is not None:
        import capo_lightsail.types.disk_info_list

        out["from_disk_info"] = (
            capo_lightsail.types.disk_info_list._deserialize_aws_json_1_1(
                data["fromDiskInfo"]
            )
        )
    return out
