"""Generated from Smithy shape ``com.amazonaws.securityagent#DeleteTargetDomainOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.target_domain_id


class DeleteTargetDomainOutput(TypedDict, closed=True):
    target_domain_id: NotRequired[
        "capo_securityagent.types.target_domain_id.TargetDomainId"
    ]
    """<p>The unique identifier of the deleted target domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteTargetDomainOutput:
    out: DeleteTargetDomainOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainId") is not None:
        out["target_domain_id"] = data["targetDomainId"]
    return out
