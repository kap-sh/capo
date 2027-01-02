"""Generated from Smithy shape ``com.amazonaws.networkmanager#EdgeOverride``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.edge_set_list


class EdgeOverride(TypedDict, closed=True):
    edge_sets: NotRequired["capo_networkmanager.types.edge_set_list.EdgeSetList"]
    """<p>The list of edge locations.</p>"""
    use_edge: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The edge that should be used when overriding the current edge order.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EdgeOverride:
    out: EdgeOverride = {}  # type: ignore[typeddict-item]
    if data.get("EdgeSets") is not None:
        import capo_networkmanager.types.edge_set_list

        out["edge_sets"] = capo_networkmanager.types.edge_set_list._deserialize_json(
            data["EdgeSets"]
        )
    if data.get("UseEdge") is not None:
        out["use_edge"] = data["UseEdge"]
    return out
