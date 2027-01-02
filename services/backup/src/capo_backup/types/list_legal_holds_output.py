"""Generated from Smithy shape ``com.amazonaws.backup#ListLegalHoldsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup.types.legal_holds_list
    import capo_backup.types.string


class ListLegalHoldsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_backup.types.string.string"]
    """<p>The next item following a partial list of returned resources. For example, if a request is made to return <code>MaxResults</code> number of resources, <code>NextToken</code> allows you to return more items in your list starting at the location pointed to by the next token.</p>"""
    legal_holds: NotRequired["capo_backup.types.legal_holds_list.LegalHoldsList"]
    """<p>This is an array of returned legal holds, both active and previous.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLegalHoldsOutput:
    out: ListLegalHoldsOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("LegalHolds") is not None:
        import capo_backup.types.legal_holds_list

        out["legal_holds"] = capo_backup.types.legal_holds_list._deserialize_json(
            data["LegalHolds"]
        )
    return out
