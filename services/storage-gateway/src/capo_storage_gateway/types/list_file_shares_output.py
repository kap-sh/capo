"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListFileSharesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.file_share_info_list
    import capo_storage_gateway.types.marker


class ListFileSharesOutput(TypedDict, closed=True):
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>If the request includes <code>Marker</code>, the response returns that value in this field.</p>"""
    next_marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>If a value is present, there are more file shares to return. In a subsequent request, use <code>NextMarker</code> as the value for <code>Marker</code> to retrieve the next set of file shares.</p>"""
    file_share_info_list: NotRequired[
        "capo_storage_gateway.types.file_share_info_list.FileShareInfoList"
    ]
    """<p>An array of information about the S3 File Gateway's file shares.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListFileSharesOutput:
    out: ListFileSharesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    if data.get("FileShareInfoList") is not None:
        import capo_storage_gateway.types.file_share_info_list

        out["file_share_info_list"] = (
            capo_storage_gateway.types.file_share_info_list._deserialize_aws_json_1_1(
                data["FileShareInfoList"]
            )
        )
    return out
