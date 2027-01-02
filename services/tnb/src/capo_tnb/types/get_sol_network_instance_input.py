"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolNetworkInstanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.ns_instance_id


class GetSolNetworkInstanceInput(TypedDict, closed=True):
    ns_instance_id: "capo_tnb.types.ns_instance_id.NsInstanceId"
    """<p>ID of the network instance.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSolNetworkInstanceInput) -> dict:
    out: dict = {}
    return out
