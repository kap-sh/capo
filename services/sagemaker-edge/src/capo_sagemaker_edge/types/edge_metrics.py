"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#EdgeMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.edge_metric

EdgeMetrics: TypeAlias = list["capo_sagemaker_edge.types.edge_metric.EdgeMetric"]


# --- restJson1 ser/de ---
def _serialize_json(value: EdgeMetrics) -> list:
    import capo_sagemaker_edge.types.edge_metric

    out: list = []
    for item in value:
        out.append(capo_sagemaker_edge.types.edge_metric._serialize_json(item))
    return out
