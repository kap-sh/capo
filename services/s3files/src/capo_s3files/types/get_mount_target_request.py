"""Generated from Smithy shape ``com.amazonaws.s3files#GetMountTargetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3files.types.mount_target_id


class GetMountTargetRequest(TypedDict, closed=True):
    mount_target_id: "capo_s3files.types.mount_target_id.MountTargetId"
    """<p>The ID of the mount target to retrieve information for.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetMountTargetRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetMountTargetRequest:
    out: GetMountTargetRequest = {}  # type: ignore[typeddict-item]
    if data.get("mountTargetId") is not None:
        out["mount_target_id"] = data["mountTargetId"]
    else:
        out["mount_target_id"] = ""
    return out
