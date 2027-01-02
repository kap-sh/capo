"""Generated from Smithy shape ``com.amazonaws.greengrassv2#AssociateServiceRoleToAccountResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.string


class AssociateServiceRoleToAccountResponse(TypedDict, closed=True):
    associated_at: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>The time when the service role was associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateServiceRoleToAccountResponse:
    out: AssociateServiceRoleToAccountResponse = {}  # type: ignore[typeddict-item]
    if data.get("AssociatedAt") is not None:
        out["associated_at"] = data["AssociatedAt"]
    return out
