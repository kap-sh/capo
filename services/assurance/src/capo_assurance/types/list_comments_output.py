"""Generated from Smithy shape ``com.amazonaws.assurance#ListCommentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_summary_list
    import capo_assurance.types.pagination_token


class ListCommentsOutput(TypedDict, closed=True):
    comments: "capo_assurance.types.comment_summary_list.CommentSummaryList"
    """<p>The list of comments.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListCommentsOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.comment_summary_list

    out["comments"] = capo_assurance.types.comment_summary_list.serialize_cbor(
        value["comments"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListCommentsOutput:
    out: ListCommentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("comments") is not None:
        import capo_assurance.types.comment_summary_list

        out["comments"] = capo_assurance.types.comment_summary_list.deserialize_cbor(
            data["comments"]
        )
    else:
        out["comments"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
