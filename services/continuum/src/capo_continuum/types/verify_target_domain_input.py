"""Generated from Smithy shape ``com.amazonaws.continuum#VerifyTargetDomainInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_id


class VerifyTargetDomainInput(TypedDict, closed=True):
    target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId"
    """<p>Unique identifier of the target domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VerifyTargetDomainInput) -> dict:
    out: dict = {}
    out["targetDomainId"] = value["target_domain_id"]
    return out
