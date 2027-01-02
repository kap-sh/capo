"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolVnfInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.get_sol_vnfc_resource_info_list
    import capo_tnb.types.vnf_operational_state


class GetSolVnfInfo(TypedDict, closed=True):
    vnf_state: NotRequired["capo_tnb.types.vnf_operational_state.VnfOperationalState"]
    """<p>State of the network function instance.</p>"""
    vnfc_resource_info: NotRequired[
        "capo_tnb.types.get_sol_vnfc_resource_info_list.GetSolVnfcResourceInfoList"
    ]
    """<p>Compute info used by the network function instance.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSolVnfInfo:
    out: GetSolVnfInfo = {}  # type: ignore[typeddict-item]
    if data.get("vnfState") is not None:
        import capo_tnb.types.vnf_operational_state

        out["vnf_state"] = capo_tnb.types.vnf_operational_state._deserialize_json(
            data["vnfState"]
        )
    if data.get("vnfcResourceInfo") is not None:
        import capo_tnb.types.get_sol_vnfc_resource_info_list

        out["vnfc_resource_info"] = (
            capo_tnb.types.get_sol_vnfc_resource_info_list._deserialize_json(
                data["vnfcResourceInfo"]
            )
        )
    return out
