"""Generated from Smithy shape ``com.amazonaws.applicationsignals#DependencyGraph``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_signals.types.edges
    import capo_application_signals.types.nodes


class DependencyGraph(TypedDict, closed=True):
    nodes: NotRequired["capo_application_signals.types.nodes.Nodes"]
    """<p>An array of nodes representing the services, resources, or other entities in the dependency graph.</p>"""
    edges: NotRequired["capo_application_signals.types.edges.Edges"]
    """<p>An array of edges representing the connections and relationships between the nodes in the dependency graph.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DependencyGraph:
    out: DependencyGraph = {}  # type: ignore[typeddict-item]
    if data.get("Nodes") is not None:
        import capo_application_signals.types.nodes

        out["nodes"] = capo_application_signals.types.nodes._deserialize_json(
            data["Nodes"]
        )
    if data.get("Edges") is not None:
        import capo_application_signals.types.edges

        out["edges"] = capo_application_signals.types.edges._deserialize_json(
            data["Edges"]
        )
    return out
