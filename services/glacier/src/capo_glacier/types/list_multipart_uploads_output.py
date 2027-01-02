"""Generated from Smithy shape ``com.amazonaws.glacier#ListMultipartUploadsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glacier.types.string
    import capo_glacier.types.uploads_list


class ListMultipartUploadsOutput(TypedDict, closed=True):
    uploads_list: NotRequired["capo_glacier.types.uploads_list.UploadsList"]
    """<p>A list of in-progress multipart uploads.</p>"""
    marker: NotRequired["capo_glacier.types.string.string"]
    """<p>An opaque string that represents where to continue pagination of the results. You use the marker in a new List Multipart Uploads request to obtain more uploads in the list. If there are no more uploads, this value is <code>null</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMultipartUploadsOutput:
    out: ListMultipartUploadsOutput = {}  # type: ignore[typeddict-item]
    if data.get("UploadsList") is not None:
        import capo_glacier.types.uploads_list

        out["uploads_list"] = capo_glacier.types.uploads_list._deserialize_json(
            data["UploadsList"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
