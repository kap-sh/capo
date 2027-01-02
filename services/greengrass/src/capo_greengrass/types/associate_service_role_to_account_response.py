"""Generated from Smithy shape ``com.amazonaws.greengrass#AssociateServiceRoleToAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrass.types.__string


class AssociateServiceRoleToAccountResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrass.types.__string.__string"]
    """The time when the service role was associated with the account."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateServiceRoleToAccountResponse:
    out: AssociateServiceRoleToAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    return out
