"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_path
    import capo_fsx.types.volume_id


class SnapmirrorDestination(TypedDict, closed=True):
    path: NotRequired["capo_fsx.types.snapmirror_path.SnapmirrorPath"]
    """<p>The path of the destination volume, in the format <code>svm_name:volume_name</code>.</p>"""
    volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the destination volume.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorDestination) -> dict:
    out: dict = {}
    if "path" in value:
        out["Path"] = value["path"]
    if "volume_id" in value:
        out["VolumeId"] = value["volume_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorDestination:
    out: SnapmirrorDestination = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    if data.get("VolumeId") is not None:
        out["volume_id"] = data["VolumeId"]
    return out
