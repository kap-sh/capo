"""Generated from Smithy shape ``com.amazonaws.omics#ListReadSetUploadPartsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.next_token
    import capo_omics.types.read_set_upload_part_list


class ListReadSetUploadPartsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_omics.types.next_token.NextToken"]
    """<p>Next token returned in the response of a previous ListReadSetUploadParts call. Used to get the next page of results.</p>"""
    parts: NotRequired[
        "capo_omics.types.read_set_upload_part_list.ReadSetUploadPartList"
    ]
    """<p>An array of upload parts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListReadSetUploadPartsResponse:
    out: ListReadSetUploadPartsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("parts") is not None:
        import capo_omics.types.read_set_upload_part_list

        out["parts"] = capo_omics.types.read_set_upload_part_list._deserialize_json(
            data["parts"]
        )
    return out
