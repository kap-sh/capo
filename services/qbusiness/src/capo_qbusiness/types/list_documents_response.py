"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListDocumentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.document_detail_list
    import capo_qbusiness.types.next_token


class ListDocumentsResponse(TypedDict, closed=True):
    document_detail_list: NotRequired[
        "capo_qbusiness.types.document_detail_list.DocumentDetailList"
    ]
    """<p>A list of document details.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the <code>maxResults</code> response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of documents.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDocumentsResponse:
    out: ListDocumentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("documentDetailList") is not None:
        import capo_qbusiness.types.document_detail_list

        out["document_detail_list"] = (
            capo_qbusiness.types.document_detail_list._deserialize_json(
                data["documentDetailList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
