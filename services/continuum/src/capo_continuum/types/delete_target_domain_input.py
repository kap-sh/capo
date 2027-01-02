"""Generated from Smithy shape ``com.amazonaws.continuum#DeleteTargetDomainInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.target_domain_id


class DeleteTargetDomainInput(TypedDict, closed=True):
    target_domain_id: "capo_continuum.types.target_domain_id.TargetDomainId"
    """<p>Unique identifier of the target domain to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteTargetDomainInput) -> dict:
    out: dict = {}
    return out
