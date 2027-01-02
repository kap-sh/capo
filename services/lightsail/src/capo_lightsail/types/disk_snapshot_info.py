"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskSnapshotInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.integer


class DiskSnapshotInfo(TypedDict, closed=True):
    size_in_gb: NotRequired["capo_lightsail.types.integer.integer"]
    """<p>The size of the disk in GB (<code>32</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DiskSnapshotInfo:
    out: DiskSnapshotInfo = {}  # type: ignore[typeddict-item]
    if data.get("sizeInGb") is not None:
        out["size_in_gb"] = data["sizeInGb"]
    return out
