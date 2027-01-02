"""Generated from Smithy shape ``com.amazonaws.dsql#GetVpcEndpointServiceNameInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.cluster_id


class GetVpcEndpointServiceNameInput(TypedDict, closed=True):
    identifier: "capo_dsql.types.cluster_id.ClusterId"
    """<p>The ID of the cluster to retrieve.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetVpcEndpointServiceNameInput) -> dict:
    out: dict = {}
    return out
