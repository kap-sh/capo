"""Generated from Smithy shape ``com.amazonaws.macie2#GetAdministratorAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.invitation


class GetAdministratorAccountResponse(TypedDict, closed=True):
    administrator: NotRequired["capo_macie2.types.invitation.Invitation"]
    """<p>The Amazon Web Services account ID for the administrator account. If the accounts are associated by an Amazon Macie membership invitation, this object also provides details about the invitation that was sent to establish the relationship between the accounts.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAdministratorAccountResponse:
    out: GetAdministratorAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("administrator") is not None:
        import capo_macie2.types.invitation

        out["administrator"] = capo_macie2.types.invitation._deserialize_json(
            data["administrator"]
        )
    return out
