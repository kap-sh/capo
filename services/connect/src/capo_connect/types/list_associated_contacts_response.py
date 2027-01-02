"""Generated from Smithy shape ``com.amazonaws.connect#ListAssociatedContactsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.associated_contact_summary_list
    import capo_connect.types.next_token


class ListAssociatedContactsResponse(TypedDict, closed=True):
    contact_summary_list: NotRequired[
        "capo_connect.types.associated_contact_summary_list.AssociatedContactSummaryList"
    ]
    """<p>List of the contact summary for all the contacts in contact tree associated with unique identifier.</p>"""
    next_token: NotRequired["capo_connect.types.next_token.NextToken"]
    """<p>If there are additional results, this is the token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssociatedContactsResponse:
    out: ListAssociatedContactsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ContactSummaryList") is not None:
        import capo_connect.types.associated_contact_summary_list

        out["contact_summary_list"] = (
            capo_connect.types.associated_contact_summary_list._deserialize_json(
                data["ContactSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
