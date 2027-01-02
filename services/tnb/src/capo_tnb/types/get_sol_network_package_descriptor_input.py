"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolNetworkPackageDescriptorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.nsd_info_id


class GetSolNetworkPackageDescriptorInput(TypedDict, closed=True):
    nsd_info_id: "capo_tnb.types.nsd_info_id.NsdInfoId"
    """<p>ID of the network service descriptor in the network package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSolNetworkPackageDescriptorInput) -> dict:
    out: dict = {}
    return out
