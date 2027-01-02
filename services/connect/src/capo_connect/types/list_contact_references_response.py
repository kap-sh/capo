"""Generated from Smithy shape ``com.amazonaws.connect#ListContactReferencesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.next_token
    import capo_connect.types.reference_summary_list


class ListContactReferencesResponse(TypedDict, closed=True):
    reference_summary_list: NotRequired[
        "capo_connect.types.reference_summary_list.ReferenceSummaryList"
    ]
    """<p>Information about the flows.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p> <important> <p>This is always returned as null in the response.</p> </important>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListContactReferencesResponse:
    out: ListContactReferencesResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReferenceSummaryList") is not None:
        import capo_connect.types.reference_summary_list

        out["reference_summary_list"] = (
            capo_connect.types.reference_summary_list._deserialize_json(
                data["ReferenceSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
