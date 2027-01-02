"""Generated from Smithy shape ``com.amazonaws.tnb#UpdateSolFunctionPackageInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.operational_state
    import capo_tnb.types.vnf_pkg_id


class UpdateSolFunctionPackageInput(TypedDict, closed=True):
    vnf_pkg_id: "capo_tnb.types.vnf_pkg_id.VnfPkgId"
    """<p>ID of the function package.</p>"""
    operational_state: "capo_tnb.types.operational_state.OperationalState"
    """<p>Operational state of the function package.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSolFunctionPackageInput) -> dict:
    out: dict = {}
    import capo_tnb.types.operational_state

    out["operationalState"] = capo_tnb.types.operational_state._serialize_json(
        value["operational_state"]
    )
    return out
