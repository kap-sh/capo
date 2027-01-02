"""Generated from Smithy shape ``com.amazonaws.efs#DescribeFileSystemsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_descriptions
    import capo_efs.types.marker


class DescribeFileSystemsResponse(TypedDict, closed=True):
    marker: NotRequired["capo_efs.types.marker.Marker"]
    """<p>Present if provided by caller in the request (String).</p>"""
    file_systems: NotRequired[
        "capo_efs.types.file_system_descriptions.FileSystemDescriptions"
    ]
    """<p>An array of file system descriptions.</p>"""
    next_marker: NotRequired["capo_efs.types.marker.Marker"]
    """<p>Present if there are more file systems than returned in the response (String). You can use the <code>NextMarker</code> in the subsequent request to fetch the descriptions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFileSystemsResponse:
    out: DescribeFileSystemsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("FileSystems") is not None:
        import capo_efs.types.file_system_descriptions

        out["file_systems"] = capo_efs.types.file_system_descriptions._deserialize_json(
            data["FileSystems"]
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
