"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDiskSnapshotResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk_snapshot


class GetDiskSnapshotResult(TypedDict, closed=True):
    disk_snapshot: NotRequired["capo_lightsail.types.disk_snapshot.DiskSnapshot"]
    """<p>An object containing information about the disk snapshot.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDiskSnapshotResult:
    out: GetDiskSnapshotResult = {}  # type: ignore[typeddict-item]
    if data.get("diskSnapshot") is not None:
        import capo_lightsail.types.disk_snapshot

        out["disk_snapshot"] = (
            capo_lightsail.types.disk_snapshot._deserialize_aws_json_1_1(
                data["diskSnapshot"]
            )
        )
    return out
