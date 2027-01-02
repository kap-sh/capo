"""Generated from Smithy shape ``com.amazonaws.neptunegraph#GraphSessionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_neptune_graph.types.graph_session_memory


class GraphSessionConfiguration(TypedDict, closed=True):
    min_memory: NotRequired[
        "capo_neptune_graph.types.graph_session_memory.GraphSessionMemory"
    ]
    """<p>The minimum Session Neptune Capacity Units (s-NCUs) available to the graph session.</p> <p>A graph session can burst up to 2x the configured min memory. For example, a <code>minMemory</code> of 4 can burst up to 8 s-NCUs, and a <code>minMemory</code> of 8 can burst up to 16 s-NCUs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GraphSessionConfiguration) -> dict:
    out: dict = {}
    if "min_memory" in value:
        out["minMemory"] = value["min_memory"]
    return out


def _deserialize_json(data: dict) -> GraphSessionConfiguration:
    out: GraphSessionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("minMemory") is not None:
        out["min_memory"] = data["minMemory"]
    return out
