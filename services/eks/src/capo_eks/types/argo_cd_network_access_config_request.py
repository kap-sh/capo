"""Generated from Smithy shape ``com.amazonaws.eks#ArgoCdNetworkAccessConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.string_list


class ArgoCdNetworkAccessConfigRequest(TypedDict, closed=True):
    vpce_ids: NotRequired["capo_eks.types.string_list.StringList"]
    """<p>A list of VPC endpoint IDs to associate with the managed Argo CD API server endpoint. Each VPC endpoint provides private connectivity from a specific VPC to the Argo CD server. You can specify multiple VPC endpoint IDs to enable access from multiple VPCs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ArgoCdNetworkAccessConfigRequest) -> dict:
    out: dict = {}
    if "vpce_ids" in value:
        import capo_eks.types.string_list

        out["vpceIds"] = capo_eks.types.string_list._serialize_json(value["vpce_ids"])
    return out
