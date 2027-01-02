"""Generated from Smithy shape ``com.amazonaws.securityagent#DeleteSecurityRequirementPackInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.security_requirement_pack_id


class DeleteSecurityRequirementPackInput(TypedDict, closed=True):
    pack_id: "capo_securityagent.types.security_requirement_pack_id.SecurityRequirementPackId"
    """<p>The unique identifier of the security requirement pack to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteSecurityRequirementPackInput) -> dict:
    out: dict = {}
    out["packId"] = value["pack_id"]
    return out
