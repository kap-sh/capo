"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#DeleteCellRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string


class DeleteCellRequest(TypedDict, closed=True):
    cell_name: "capo_route53_recovery_readiness.types.__string.__string"
    """<p>The name of the cell.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCellRequest) -> dict:
    out: dict = {}
    return out
