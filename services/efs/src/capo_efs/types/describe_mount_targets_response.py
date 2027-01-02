"""Generated from Smithy shape ``com.amazonaws.efs#DescribeMountTargetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.marker
    import capo_efs.types.mount_target_descriptions


class DescribeMountTargetsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_efs.types.marker.Marker"]
    """<p>If the request included the <code>Marker</code>, the response returns that value in this field.</p>"""
    mount_targets: NotRequired[
        "capo_efs.types.mount_target_descriptions.MountTargetDescriptions"
    ]
    """<p>Returns the file system's mount targets as an array of <code>MountTargetDescription</code> objects.</p>"""
    next_marker: NotRequired["capo_efs.types.marker.Marker"]
    """<p>If a value is present, there are more mount targets to return. In a subsequent request, you can provide <code>Marker</code> in your request with this value to retrieve the next set of mount targets.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMountTargetsResponse:
    out: DescribeMountTargetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("MountTargets") is not None:
        import capo_efs.types.mount_target_descriptions

        out["mount_targets"] = (
            capo_efs.types.mount_target_descriptions._deserialize_json(
                data["MountTargets"]
            )
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
