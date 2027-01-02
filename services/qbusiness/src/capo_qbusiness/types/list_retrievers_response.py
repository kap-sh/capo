"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListRetrieversResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.next_token
    import capo_qbusiness.types.retrievers


class ListRetrieversResponse(TypedDict, closed=True):
    retrievers: NotRequired["capo_qbusiness.types.retrievers.Retrievers"]
    """<p>An array of summary information for one or more retrievers.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the response is truncated, Amazon Q Business returns this token, which you can use in a later request to list the next set of retrievers.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRetrieversResponse:
    out: ListRetrieversResponse = {}  # type: ignore[typeddict-item]
    if data.get("retrievers") is not None:
        import capo_qbusiness.types.retrievers

        out["retrievers"] = capo_qbusiness.types.retrievers._deserialize_json(
            data["retrievers"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
