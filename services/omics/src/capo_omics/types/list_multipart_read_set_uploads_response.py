"""Generated from Smithy shape ``com.amazonaws.omics#ListMultipartReadSetUploadsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.multipart_read_set_upload_list
    import capo_omics.types.next_token


class ListMultipartReadSetUploadsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>Next token returned in the response of a previous ListMultipartReadSetUploads call. Used to get the next page of results.</p>"""
    uploads: NotRequired[
        "capo_omics.types.multipart_read_set_upload_list.MultipartReadSetUploadList"
    ]
    """<p>An array of multipart uploads.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListMultipartReadSetUploadsResponse:
    out: ListMultipartReadSetUploadsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("uploads") is not None:
        import capo_omics.types.multipart_read_set_upload_list

        out["uploads"] = (
            capo_omics.types.multipart_read_set_upload_list._deserialize_json(
                data["uploads"]
            )
        )
    return out
