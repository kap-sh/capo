"""Generated from Smithy shape ``com.amazonaws.securityhub#GetAdministratorAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.invitation


class GetAdministratorAccountResponse(TypedDict, closed=True):
    administrator: NotRequired["capo_securityhub.types.invitation.Invitation"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAdministratorAccountResponse:
    out: GetAdministratorAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("Administrator") is not None:
        import capo_securityhub.types.invitation

        out["administrator"] = capo_securityhub.types.invitation._deserialize_json(
            data["Administrator"]
        )
    return out
