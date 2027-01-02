"""Generated from Smithy shape ``com.amazonaws.lightsail#ExportSnapshotRecordSourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk_snapshot_info
    import capo_lightsail.types.export_snapshot_record_source_type
    import capo_lightsail.types.instance_snapshot_info
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.non_empty_string


class ExportSnapshotRecordSourceInfo(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_lightsail.types.export_snapshot_record_source_type.ExportSnapshotRecordSourceType"
    ]
    """<p>The Lightsail resource type (<code>InstanceSnapshot</code> or <code>DiskSnapshot</code>).</p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The date when the source instance or disk snapshot was created.</p>"""
    name: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The name of the source instance or disk snapshot.</p>"""
    arn: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The Amazon Resource Name (ARN) of the source instance or disk snapshot.</p>"""
    from_resource_name: NotRequired[
        "capo_lightsail.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the snapshot's source instance or disk.</p>"""
    from_resource_arn: NotRequired[
        "capo_lightsail.types.non_empty_string.NonEmptyString"
    ]
    """<p>The Amazon Resource Name (ARN) of the snapshot's source instance or disk.</p>"""
    instance_snapshot_info: NotRequired[
        "capo_lightsail.types.instance_snapshot_info.InstanceSnapshotInfo"
    ]
    """<p>A list of objects describing an instance snapshot.</p>"""
    disk_snapshot_info: NotRequired[
        "capo_lightsail.types.disk_snapshot_info.DiskSnapshotInfo"
    ]
    """<p>A list of objects describing a disk snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ExportSnapshotRecordSourceInfo:
    out: ExportSnapshotRecordSourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.export_snapshot_record_source_type

        out["resource_type"] = (
            capo_lightsail.types.export_snapshot_record_source_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("fromResourceName") is not None:
        out["from_resource_name"] = data["fromResourceName"]
    if data.get("fromResourceArn") is not None:
        out["from_resource_arn"] = data["fromResourceArn"]
    if data.get("instanceSnapshotInfo") is not None:
        import capo_lightsail.types.instance_snapshot_info

        out["instance_snapshot_info"] = (
            capo_lightsail.types.instance_snapshot_info._deserialize_aws_json_1_1(
                data["instanceSnapshotInfo"]
            )
        )
    if data.get("diskSnapshotInfo") is not None:
        import capo_lightsail.types.disk_snapshot_info

        out["disk_snapshot_info"] = (
            capo_lightsail.types.disk_snapshot_info._deserialize_aws_json_1_1(
                data["diskSnapshotInfo"]
            )
        )
    return out
