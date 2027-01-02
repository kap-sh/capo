"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListDataSetRevisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.list_of_revision_entry
    import capo_dataexchange.types.next_token


class ListDataSetRevisionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_dataexchange.types.next_token.NextToken"]
    """<p>The token value retrieved from a previous call to access the next page of results.</p>"""
    revisions: NotRequired[
        "capo_dataexchange.types.list_of_revision_entry.ListOfRevisionEntry"
    ]
    """<p>The asset objects listed by the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataSetRevisionsResponse:
    out: ListDataSetRevisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Revisions") is not None:
        import capo_dataexchange.types.list_of_revision_entry

        out["revisions"] = (
            capo_dataexchange.types.list_of_revision_entry._deserialize_json(
                data["Revisions"]
            )
        )
    return out
