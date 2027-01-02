"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolFunctionPackageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.vnf_pkg_id


class GetSolFunctionPackageInput(TypedDict, closed=True):
    vnf_pkg_id: "capo_tnb.types.vnf_pkg_id.VnfPkgId"
    """<p>ID of the function package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetSolFunctionPackageInput) -> dict:
    out: dict = {}
    return out
