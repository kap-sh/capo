"""Generated from Smithy shape ``com.amazonaws.tnb#CancelSolNetworkOperationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.ns_lcm_op_occ_id


class CancelSolNetworkOperationInput(TypedDict, closed=True):
    ns_lcm_op_occ_id: "capo_tnb.types.ns_lcm_op_occ_id.NsLcmOpOccId"
    """<p>The identifier of the network operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CancelSolNetworkOperationInput) -> dict:
    out: dict = {}
    return out
