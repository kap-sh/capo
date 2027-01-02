"""Generated from Smithy shape ``com.amazonaws.mgn#DeleteVcenterClientRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.vcenter_client_id


class DeleteVcenterClientRequest(TypedDict, closed=True):
    vcenter_client_id: "capo_mgn.types.vcenter_client_id.VcenterClientID"
    """<p>ID of resource to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteVcenterClientRequest) -> dict:
    out: dict = {}
    out["vcenterClientID"] = value["vcenter_client_id"]
    return out
