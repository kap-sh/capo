"""Generated from Smithy shape ``com.amazonaws.continuum#DeleteTargetDomainOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_id


class DeleteTargetDomainOutput(TypedDict, closed=True):
    target_domain_id: NotRequired[
        "capo_continuum.types.target_domain_id.TargetDomainId"
    ]
    """<p>Unique identifier of the deleted target domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteTargetDomainOutput) -> dict:
    out: dict = {}
    if "target_domain_id" in value:
        out["targetDomainId"] = value["target_domain_id"]
    return out


def deserialize_json(data: dict) -> DeleteTargetDomainOutput:
    out: DeleteTargetDomainOutput = {}  # type: ignore[typeddict-item]
    if data.get("targetDomainId") is not None:
        out["target_domain_id"] = data["targetDomainId"]
    return out
