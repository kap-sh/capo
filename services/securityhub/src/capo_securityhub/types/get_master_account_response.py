"""Generated from Smithy shape ``com.amazonaws.securityhub#GetMasterAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.invitation


class GetMasterAccountResponse(TypedDict, closed=True):
    master: NotRequired["capo_securityhub.types.invitation.Invitation"]
    """<p>A list of details about the Security Hub CSPM administrator account for the current member account. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMasterAccountResponse:
    out: GetMasterAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("Master") is not None:
        import capo_securityhub.types.invitation

        out["master"] = capo_securityhub.types.invitation._deserialize_json(
            data["Master"]
        )
    return out
