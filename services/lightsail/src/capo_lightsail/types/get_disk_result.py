"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDiskResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk


class GetDiskResult(TypedDict, closed=True):
    disk: NotRequired["capo_lightsail.types.disk.Disk"]
    """<p>An object containing information about the disk.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDiskResult:
    out: GetDiskResult = {}  # type: ignore[typeddict-item]
    if data.get("disk") is not None:
        import capo_lightsail.types.disk

        out["disk"] = capo_lightsail.types.disk._deserialize_aws_json_1_1(data["disk"])
    return out
