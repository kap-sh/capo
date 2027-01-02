"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListFileSystemAssociationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_system_association_summary_list
    import capo_storage_gateway.types.marker


class ListFileSystemAssociationsOutput(TypedDict, closed=True):
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>If the request includes <code>Marker</code>, the response returns that value in this field.</p>"""
    next_marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>If a value is present, there are more file system associations to return. In a subsequent request, use <code>NextMarker</code> as the value for <code>Marker</code> to retrieve the next set of file system associations.</p>"""
    file_system_association_summary_list: NotRequired[
        "capo_storage_gateway.types.file_system_association_summary_list.FileSystemAssociationSummaryList"
    ]
    """<p>An array of information about the Amazon FSx gateway's file system associations.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFileSystemAssociationsOutput:
    out: ListFileSystemAssociationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("FileSystemAssociationSummaryList") is not None:
        import capo_storage_gateway.types.file_system_association_summary_list

        out["file_system_association_summary_list"] = (
            capo_storage_gateway.types.file_system_association_summary_list._deserialize_aws_json_1_1(
                data["FileSystemAssociationSummaryList"]
            )
        )
    return out
