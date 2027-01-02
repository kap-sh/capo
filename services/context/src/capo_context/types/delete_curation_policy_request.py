"""Generated from Smithy shape ``com.amazonaws.context#DeleteCurationPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.curation_policy_id


class DeleteCurationPolicyRequest(TypedDict, closed=True):
    curation_policy_id: "capo_context.types.curation_policy_id.CurationPolicyId"
    """<p>The ID of the curation policy to delete.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteCurationPolicyRequest) -> dict:
    out: dict = {}
    out["curationPolicyId"] = value["curation_policy_id"]
    return out
