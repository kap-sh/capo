"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#EdgePropertySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.topology_type


class EdgePropertySummary(TypedDict, closed=True):
    topology_type: NotRequired["capo_resiliencehubv2.types.topology_type.TopologyType"]
    """<p>The topology type of the edge.</p>"""
    label: NotRequired["str"]
    """<p>Human-readable relationship description. Only present for LLM-inferred edges.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EdgePropertySummary:
    out: EdgePropertySummary = {}  # type: ignore[typeddict-item]
    if data.get("topologyType") is not None:
        import capo_resiliencehubv2.types.topology_type

        out["topology_type"] = (
            capo_resiliencehubv2.types.topology_type._deserialize_json(
                data["topologyType"]
            )
        )
    if data.get("label") is not None:
        out["label"] = data["label"]
    return out
