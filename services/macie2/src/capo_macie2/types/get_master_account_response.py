"""Generated from Smithy shape ``com.amazonaws.macie2#GetMasterAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.invitation


class GetMasterAccountResponse(TypedDict, closed=True):
    master: NotRequired["capo_macie2.types.invitation.Invitation"]
    """<p>(Deprecated) The Amazon Web Services account ID for the administrator account. If the accounts are associated by a Macie membership invitation, this object also provides details about the invitation that was sent to establish the relationship between the accounts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMasterAccountResponse:
    out: GetMasterAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("master") is not None:
        import capo_macie2.types.invitation

        out["master"] = capo_macie2.types.invitation._deserialize_json(data["master"])
    return out
