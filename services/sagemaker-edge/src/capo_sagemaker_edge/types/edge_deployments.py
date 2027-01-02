"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#EdgeDeployments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.edge_deployment

EdgeDeployments: TypeAlias = list[
    "capo_sagemaker_edge.types.edge_deployment.EdgeDeployment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EdgeDeployments:
    import capo_sagemaker_edge.types.edge_deployment

    out: EdgeDeployments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_edge.types.edge_deployment._deserialize_json(item))
    return out
